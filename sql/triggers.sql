
-- 1. Trigger: Update Member Timestamp
CREATE OR REPLACE FUNCTION fn_update_timestamp() RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_update_member_timestamp
BEFORE UPDATE ON Member
FOR EACH ROW
EXECUTE FUNCTION fn_update_timestamp();


-- 2. Trigger: Prevent Class Overbooking
-- Checks if the class is full before allowing a new attendance record.
CREATE OR REPLACE FUNCTION fn_check_class_capacity() RETURNS TRIGGER AS $$
DECLARE
    v_capacity INT;
    v_count INT;
BEGIN
    -- Get Class Capacity
    SELECT capacity INTO v_capacity FROM Class WHERE class_id = NEW.class_id;
    -- Get Current Attendance Count
    SELECT COUNT(*) INTO v_count FROM Attendance WHERE class_id = NEW.class_id;
    
    IF v_count >= v_capacity THEN
        RAISE EXCEPTION 'Class is fully booked (Capacity: %)', v_capacity;
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_prevent_overbooking
BEFORE INSERT ON Attendance
FOR EACH ROW
EXECUTE FUNCTION fn_check_class_capacity();


-- 3. Trigger: Update Equipment Service Date
-- Automatically updates Equipment.last_service_date when a new MaintenanceLog is added.
CREATE OR REPLACE FUNCTION fn_update_equipment_service() RETURNS TRIGGER AS $$
BEGIN
    UPDATE Equipment
    SET last_service_date = NEW.service_date
    WHERE equipment_id = NEW.equipment_id;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_update_equipment_service
AFTER INSERT ON MaintenanceLog
FOR EACH ROW
EXECUTE FUNCTION fn_update_equipment_service();


-- 4. Trigger: Audit Payment Deletion
-- Logs deleted payments into the PaymentAudit table for security.
CREATE OR REPLACE FUNCTION fn_audit_payment_delete() RETURNS TRIGGER AS $$
BEGIN
    INSERT INTO PaymentAudit (payment_id, amount, deleted_by)
    VALUES (OLD.payment_id, OLD.amount, current_user);
    RETURN OLD;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_audit_payment_deletion
AFTER DELETE ON Payment
FOR EACH ROW
EXECUTE FUNCTION fn_audit_payment_delete();


-- 5. Trigger: Protect System Admin
-- Prevents the accidental or malicious deletion of the main Admin account.
CREATE OR REPLACE FUNCTION fn_protect_admin() RETURNS TRIGGER AS $$
BEGIN
    -- Protect main admin by role only, not hardcoded email
    IF OLD.role = 'Manager' THEN
        RAISE EXCEPTION 'Cannot delete the System Admin account';
    END IF;
    RETURN OLD;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_protect_admin
BEFORE DELETE ON Staff
FOR EACH ROW
EXECUTE FUNCTION fn_protect_admin();


-- 6. Trigger: Auto-Calculate Subscription End Date
-- If end_date is not provided, calculates it based on the Plan's duration.
CREATE OR REPLACE FUNCTION fn_calculate_subscription_end() RETURNS TRIGGER AS $$
DECLARE
    v_duration INT;
BEGIN
    IF NEW.end_date IS NULL THEN
        SELECT duration_months INTO v_duration FROM MembershipPlan WHERE plan_id = NEW.plan_id;
        -- Calculate end date: start_date + duration months
        NEW.end_date = NEW.start_date + (v_duration || ' months')::INTERVAL;
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_calculate_subscription_end
BEFORE INSERT ON Subscription
FOR EACH ROW
EXECUTE FUNCTION fn_calculate_subscription_end();

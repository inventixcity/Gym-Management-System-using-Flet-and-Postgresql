
-- 1. View for Active Members with Plan Details
CREATE OR REPLACE VIEW v_active_members AS
SELECT 
    m.member_id,
    m.name AS member_name,
    b.name AS branch_name,
    mp.name AS plan_name,
    m.phone,
    m.status,
    m.join_date
FROM Member m
JOIN Branch b ON m.branch_id = b.branch_id
JOIN MembershipPlan mp ON m.membership_plan_id = mp.plan_id
WHERE m.status = 'Active';

-- 2. View for Branch Revenue Analytics
CREATE OR REPLACE VIEW v_branch_revenue AS
SELECT 
    b.name AS branch_name, 
    SUM(mp.fee - (mp.fee * COALESCE(m.discount, 0) / 100)) as total_revenue
FROM Member m
JOIN Branch b ON m.branch_id = b.branch_id
JOIN MembershipPlan mp ON m.membership_plan_id = mp.plan_id
WHERE m.status = 'Active'
GROUP BY b.name;

-- 3. View for Popular Classes
CREATE OR REPLACE VIEW v_popular_classes AS
SELECT 
    c.class_name, 
    COUNT(a.attendance_id) as attendance_count
FROM Class c
LEFT JOIN Attendance a ON c.class_id = a.class_id
GROUP BY c.class_id, c.class_name
ORDER BY attendance_count DESC
LIMIT 5;

-- 4. View for Upcoming Maintenance
CREATE OR REPLACE VIEW v_upcoming_maintenance AS
SELECT 
    e.name AS equipment_name, 
    m.next_due_date, 
    m.technician_name
FROM MaintenanceLog m
JOIN Equipment e ON m.equipment_id = e.equipment_id
WHERE m.next_due_date >= CURRENT_DATE
ORDER BY m.next_due_date ASC
LIMIT 5;


-- 1. Procedure to Add a New Member
CREATE OR REPLACE PROCEDURE sp_add_member(
    p_branch_id INT,
    p_plan_id INT,
    p_name VARCHAR,
    p_gender VARCHAR,
    p_phone VARCHAR,
    p_email VARCHAR,
    p_address TEXT,
    p_status VARCHAR,
    p_discount DECIMAL,
    INOUT p_new_id INT DEFAULT NULL
)
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO Member (branch_id, membership_plan_id, name, gender, phone, email, address, status, discount)
    VALUES (p_branch_id, p_plan_id, p_name, p_gender, p_phone, p_email, p_address, p_status, p_discount)
    RETURNING member_id INTO p_new_id;
END;
$$;

-- 2. Procedure to Update Member Status
CREATE OR REPLACE PROCEDURE sp_update_member_status(
    p_member_id INT,
    p_status VARCHAR
)
LANGUAGE plpgsql
AS $$
BEGIN
    UPDATE Member 
    SET status = p_status 
    WHERE member_id = p_member_id;
END;
$$;

-- 3. Procedure to Add Staff
CREATE OR REPLACE PROCEDURE sp_add_staff(
    p_branch_id INT,
    p_name VARCHAR,
    p_role VARCHAR,
    p_phone VARCHAR,
    p_email VARCHAR,
    p_salary DECIMAL,
    p_hire_date DATE,
    p_password_hash VARCHAR,
    INOUT p_new_id INT DEFAULT NULL
)
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO Staff (branch_id, name, role, phone, email, salary, hire_date, password_hash)
    VALUES (p_branch_id, p_name, p_role, p_phone, p_email, p_salary, p_hire_date, p_password_hash)
    RETURNING staff_id INTO p_new_id;
END;
$$;

-- 4. Procedure to Record Attendance (Check-in)
CREATE OR REPLACE PROCEDURE sp_checkin_member(
    p_class_id INT,
    p_member_id INT,
    INOUT p_new_id INT DEFAULT NULL
)
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO Attendance (class_id, member_id, checkin_time, status)
    VALUES (p_class_id, p_member_id, CURRENT_TIMESTAMP, 'Present')
    RETURNING attendance_id INTO p_new_id;
END;
$$;

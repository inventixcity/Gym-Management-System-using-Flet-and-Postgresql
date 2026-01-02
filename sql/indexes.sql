
-- 1. Indexes for Foreign Keys (Speed up JOINs)
CREATE INDEX IF NOT EXISTS idx_staff_branch ON Staff(branch_id);
CREATE INDEX IF NOT EXISTS idx_member_branch ON Member(branch_id);
CREATE INDEX IF NOT EXISTS idx_member_plan ON Member(membership_plan_id);
CREATE INDEX IF NOT EXISTS idx_subscription_member ON Subscription(member_id);
CREATE INDEX IF NOT EXISTS idx_payment_member ON Payment(member_id);
CREATE INDEX IF NOT EXISTS idx_class_branch ON Class(branch_id);
CREATE INDEX IF NOT EXISTS idx_class_trainer ON Class(trainer_id);
CREATE INDEX IF NOT EXISTS idx_attendance_class ON Attendance(class_id);
CREATE INDEX IF NOT EXISTS idx_attendance_member ON Attendance(member_id);
CREATE INDEX IF NOT EXISTS idx_equipment_branch ON Equipment(branch_id);
CREATE INDEX IF NOT EXISTS idx_maintenance_equipment ON MaintenanceLog(equipment_id);

-- 2. Indexes for Frequent Search Columns (Speed up WHERE clauses)
CREATE INDEX IF NOT EXISTS idx_member_email ON Member(email);
CREATE INDEX IF NOT EXISTS idx_member_phone ON Member(phone);
CREATE INDEX IF NOT EXISTS idx_staff_email ON Staff(email);
CREATE INDEX IF NOT EXISTS idx_member_status ON Member(status);
CREATE INDEX IF NOT EXISTS idx_payment_date ON Payment(payment_date);
CREATE INDEX IF NOT EXISTS idx_attendance_checkin ON Attendance(checkin_time);
CREATE INDEX IF NOT EXISTS idx_maintenance_next_due ON MaintenanceLog(next_due_date);
CREATE INDEX IF NOT EXISTS idx_subscription_end_date ON Subscription(end_date);

-- 3. Composite Indexes (Speed up specific queries)
-- For finding active members in a specific branch
CREATE INDEX IF NOT EXISTS idx_member_branch_status ON Member(branch_id, status);
-- For finding payments by a member sorted by date
CREATE INDEX IF NOT EXISTS idx_payment_member_date ON Payment(member_id, payment_date DESC);

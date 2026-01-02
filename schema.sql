-- Drop tables if they exist to ensure a clean slate (Order matters due to FKs)
DROP TABLE IF EXISTS PasswordResetRequests CASCADE;
DROP TABLE IF EXISTS PaymentAudit CASCADE;
DROP TABLE IF EXISTS MaintenanceLog CASCADE; 
DROP TABLE IF EXISTS Equipment CASCADE;
DROP TABLE IF EXISTS Attendance CASCADE;
DROP TABLE IF EXISTS Class CASCADE;
DROP TABLE IF EXISTS Payment CASCADE;
DROP TABLE IF EXISTS Subscription CASCADE;
DROP TABLE IF EXISTS MembershipPlan CASCADE;
DROP TABLE IF EXISTS Member CASCADE;
DROP TABLE IF EXISTS Staff CASCADE;
DROP TABLE IF EXISTS Branch CASCADE;

-- 1. Branch Table (Added address, postal_code, operating_hours)
CREATE TABLE Branch (
    branch_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    city VARCHAR(100) NOT NULL,
    address TEXT,
    postal_code VARCHAR(20),
    contact_no VARCHAR(20) UNIQUE,
    email VARCHAR(100),
    operating_hours VARCHAR(100),
    password_hash VARCHAR(255) -- Added for Branch Login
);

-- 2. Staff Table (Already 7 columns)
CREATE TABLE Staff (
    staff_id SERIAL PRIMARY KEY,
    branch_id INTEGER REFERENCES Branch(branch_id) ON DELETE CASCADE,
    name VARCHAR(100) NOT NULL,
    role VARCHAR(50) NOT NULL,
    phone VARCHAR(20) UNIQUE,
    email VARCHAR(100) UNIQUE,
    password_hash VARCHAR(255) DEFAULT 'scrypt:32768:8:1$default$hash', -- Placeholder
    salary DECIMAL(10, 2),
    hire_date DATE
);

-- 3. MembershipPlan Table (Moved up to be referenced by Member)
CREATE TABLE MembershipPlan (
    plan_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    duration_months INTEGER NOT NULL,
    fee DECIMAL(10, 2) NOT NULL CHECK (fee >= 0),
    signup_fee DECIMAL(10, 2) DEFAULT 0,
    description TEXT,
    features TEXT,
    is_active BOOLEAN DEFAULT TRUE
);

-- 4. Member Table (Added membership_plan_id and discount)
CREATE TABLE Member (
    member_id SERIAL PRIMARY KEY,
    branch_id INTEGER REFERENCES Branch(branch_id) ON DELETE SET NULL,
    membership_plan_id INTEGER REFERENCES MembershipPlan(plan_id) ON DELETE SET NULL,
    name VARCHAR(100) NOT NULL,
    gender VARCHAR(10),
    phone VARCHAR(20) UNIQUE,
    email VARCHAR(100) UNIQUE,
    address TEXT,
    join_date DATE DEFAULT CURRENT_DATE,
    status VARCHAR(20) DEFAULT 'Active',
    discount DECIMAL(5, 2) DEFAULT 0,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 5. Subscription Table (Added payment_mode, auto_renewal, cancellation_date)
CREATE TABLE Subscription (
    subscription_id SERIAL PRIMARY KEY,
    member_id INTEGER REFERENCES Member(member_id) ON DELETE CASCADE,
    plan_id INTEGER REFERENCES MembershipPlan(plan_id) ON DELETE SET NULL,
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    payment_mode VARCHAR(50),
    auto_renewal BOOLEAN DEFAULT FALSE,
    cancellation_date DATE,
    status VARCHAR(20) DEFAULT 'Active'
);

-- 6. Payment Table (Already 7 columns)
CREATE TABLE Payment (
    payment_id SERIAL PRIMARY KEY,
    member_id INTEGER REFERENCES Member(member_id) ON DELETE CASCADE,
    subscription_id INTEGER REFERENCES Subscription(subscription_id) ON DELETE SET NULL,
    amount DECIMAL(10, 2) NOT NULL,
    payment_date DATE DEFAULT CURRENT_DATE,
    method VARCHAR(50),
    transaction_id VARCHAR(100),
    status VARCHAR(20) DEFAULT 'Completed'
);

-- 7. Class Table (Already 7 columns)
CREATE TABLE Class (
    class_id SERIAL PRIMARY KEY,
    branch_id INTEGER REFERENCES Branch(branch_id) ON DELETE CASCADE,
    trainer_id INTEGER REFERENCES Staff(staff_id) ON DELETE SET NULL,
    class_name VARCHAR(100) NOT NULL,
    start_time TIMESTAMP NOT NULL,
    end_time TIMESTAMP NOT NULL,
    capacity INTEGER NOT NULL,
    room_number VARCHAR(20)
);

-- 8. Attendance Table (Added checkout_time, performance_rating, notes)
CREATE TABLE Attendance (
    attendance_id SERIAL PRIMARY KEY,
    class_id INTEGER REFERENCES Class(class_id) ON DELETE CASCADE,
    member_id INTEGER REFERENCES Member(member_id) ON DELETE CASCADE,
    checkin_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    checkout_time TIMESTAMP,
    performance_rating INTEGER CHECK (performance_rating BETWEEN 1 AND 5),
    notes TEXT,
    status VARCHAR(20) DEFAULT 'Present'
);

-- 9. Equipment Table (Added manufacturer, model_no, warranty_expiry)
CREATE TABLE Equipment (
    equipment_id SERIAL PRIMARY KEY,
    branch_id INTEGER REFERENCES Branch(branch_id) ON DELETE CASCADE,
    name VARCHAR(100) NOT NULL,
    manufacturer VARCHAR(100),
    model_no VARCHAR(100),
    purchase_date DATE,
    warranty_expiry DATE,
    condition VARCHAR(50),
    last_service_date DATE
);

-- 10. MaintenanceLog Table (Added cost, technician_name, next_due_date)
CREATE TABLE MaintenanceLog (
    log_id SERIAL PRIMARY KEY,
    equipment_id INTEGER REFERENCES Equipment(equipment_id) ON DELETE CASCADE,
    staff_id INTEGER REFERENCES Staff(staff_id) ON DELETE SET NULL,
    service_date DATE DEFAULT CURRENT_DATE,
    cost DECIMAL(10, 2),
    technician_name VARCHAR(100),
    remarks TEXT,
    next_due_date DATE
);

-- 11. PaymentAudit Table (For Trigger Logging)
CREATE TABLE PaymentAudit (
    audit_id SERIAL PRIMARY KEY,
    payment_id INTEGER,
    amount DECIMAL(10, 2),
    deleted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    deleted_by VARCHAR(50)
);

-- 12. PasswordResetRequests Table (For Forgot Password)
CREATE TABLE PasswordResetRequests (
    request_id SERIAL PRIMARY KEY,
    email VARCHAR(255) NOT NULL,
    user_type VARCHAR(50) NOT NULL DEFAULT 'Branch',
    status VARCHAR(20) DEFAULT 'Pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

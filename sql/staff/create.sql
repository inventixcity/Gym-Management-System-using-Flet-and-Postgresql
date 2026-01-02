INSERT INTO Staff (branch_id, name, role, phone, email, salary, hire_date, password_hash)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
RETURNING staff_id;
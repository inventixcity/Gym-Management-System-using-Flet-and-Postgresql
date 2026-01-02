INSERT INTO Member (branch_id, membership_plan_id, name, gender, phone, email, address, status, discount)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
RETURNING member_id;
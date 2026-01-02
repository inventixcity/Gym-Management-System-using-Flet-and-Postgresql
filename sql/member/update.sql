UPDATE Member
SET branch_id = %s, membership_plan_id = %s, name = %s, gender = %s, phone = %s, email = %s, address = %s, status = %s, discount = %s
WHERE member_id = %s;
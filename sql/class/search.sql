SELECT c.*, b.name as branch_name, s.name as trainer_name, s.role as trainer_role
FROM Class c
JOIN Branch b ON c.branch_id = b.branch_id
LEFT JOIN Staff s ON c.trainer_id = s.staff_id
WHERE c.class_name ILIKE %s OR s.name ILIKE %s
ORDER BY c.start_time;
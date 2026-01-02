SELECT s.*, b.name as branch_name 
FROM Staff s
LEFT JOIN Branch b ON s.branch_id = b.branch_id
ORDER BY s.staff_id;
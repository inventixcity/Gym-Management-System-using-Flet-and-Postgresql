SELECT s.*, b.name as branch_name 
FROM Staff s
LEFT JOIN Branch b ON s.branch_id = b.branch_id
WHERE s.branch_id = %s
ORDER BY s.staff_id ASC;
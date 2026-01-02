SELECT s.*, b.name as branch_name 
FROM Staff s
JOIN Branch b ON s.branch_id = b.branch_id
WHERE s.role = %s
ORDER BY s.name;
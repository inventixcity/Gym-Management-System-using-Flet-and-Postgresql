SELECT s.*, b.name as branch_name
FROM Staff s
LEFT JOIN Branch b ON s.branch_id = b.branch_id
WHERE 
    LOWER(s.name) LIKE LOWER(%s) OR 
    LOWER(s.role) LIKE LOWER(%s) OR 
    LOWER(s.email) LIKE LOWER(%s)
ORDER BY s.staff_id ASC;
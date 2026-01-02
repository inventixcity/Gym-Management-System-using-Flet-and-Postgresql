SELECT e.*, b.name as branch_name
FROM Equipment e
LEFT JOIN Branch b ON e.branch_id = b.branch_id
WHERE 
    LOWER(e.name) LIKE LOWER(%s) OR 
    LOWER(e.model_no) LIKE LOWER(%s) OR
    LOWER(e.manufacturer) LIKE LOWER(%s)
ORDER BY e.equipment_id ASC;
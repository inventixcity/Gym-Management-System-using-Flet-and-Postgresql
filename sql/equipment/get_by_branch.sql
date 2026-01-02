SELECT e.*, b.name as branch_name
FROM Equipment e
LEFT JOIN Branch b ON e.branch_id = b.branch_id
WHERE e.branch_id = %s
ORDER BY e.equipment_id ASC;
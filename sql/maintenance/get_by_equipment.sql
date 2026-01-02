SELECT m.*, e.name as equipment_name, s.name as staff_name
FROM MaintenanceLog m
JOIN Equipment e ON m.equipment_id = e.equipment_id
LEFT JOIN Staff s ON m.staff_id = s.staff_id
WHERE m.equipment_id = %s
ORDER BY m.log_id ASC;
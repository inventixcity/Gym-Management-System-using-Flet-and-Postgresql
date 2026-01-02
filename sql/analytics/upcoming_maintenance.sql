SELECT e.name, m.next_due_date, m.technician_name
FROM MaintenanceLog m
JOIN Equipment e ON m.equipment_id = e.equipment_id
WHERE m.next_due_date >= CURRENT_DATE
ORDER BY m.next_due_date ASC
LIMIT 5;
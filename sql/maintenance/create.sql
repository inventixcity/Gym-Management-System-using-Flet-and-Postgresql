INSERT INTO MaintenanceLog (equipment_id, staff_id, service_date, cost, technician_name, remarks, next_due_date)
VALUES (%s, %s, %s, %s, %s, %s, %s)
RETURNING log_id;
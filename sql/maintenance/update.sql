UPDATE MaintenanceLog
SET staff_id = %s, service_date = %s, cost = %s, technician_name = %s, remarks = %s, next_due_date = %s
WHERE log_id = %s;
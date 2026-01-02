INSERT INTO Equipment (branch_id, name, manufacturer, model_no, purchase_date, warranty_expiry, condition, last_service_date)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
RETURNING equipment_id;
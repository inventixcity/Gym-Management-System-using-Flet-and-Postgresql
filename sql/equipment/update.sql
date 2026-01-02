UPDATE Equipment
SET branch_id = %s, name = %s, manufacturer = %s, model_no = %s, purchase_date = %s, warranty_expiry = %s, condition = %s, last_service_date = %s
WHERE equipment_id = %s;
INSERT INTO Branch (name, city, address, postal_code, contact_no, email, operating_hours, password_hash)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
RETURNING branch_id;
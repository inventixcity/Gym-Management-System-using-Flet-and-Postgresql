UPDATE Payment
SET amount = %s, payment_date = %s, method = %s, status = %s, transaction_id = %s
WHERE payment_id = %s;

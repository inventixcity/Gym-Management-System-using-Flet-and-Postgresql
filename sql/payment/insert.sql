INSERT INTO Payment (member_id, subscription_id, amount, payment_date, method, transaction_id, status)
VALUES (%s, %s, %s, CURRENT_DATE, %s, %s, 'Completed')
RETURNING payment_id;

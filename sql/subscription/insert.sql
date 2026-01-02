INSERT INTO Subscription (member_id, plan_id, start_date, end_date, payment_mode, auto_renewal, status)
VALUES (%s, %s, %s, %s, %s, %s, 'Active')
RETURNING subscription_id;

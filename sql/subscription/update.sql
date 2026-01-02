UPDATE Subscription
SET plan_id = %s, start_date = %s, end_date = %s, payment_mode = %s, auto_renewal = %s, status = %s
WHERE subscription_id = %s;

SELECT p.*, m.name as member_name, s.plan_id
FROM Payment p
JOIN Member m ON p.member_id = m.member_id
LEFT JOIN Subscription s ON p.subscription_id = s.subscription_id
ORDER BY p.payment_id ASC;

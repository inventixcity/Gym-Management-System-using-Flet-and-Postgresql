SELECT s.*, mp.name as plan_name, mp.duration_months
FROM Subscription s
JOIN MembershipPlan mp ON s.plan_id = mp.plan_id
WHERE s.member_id = %s
ORDER BY s.subscription_id ASC;

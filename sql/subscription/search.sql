SELECT s.*, m.name as member_name, mp.name as plan_name
FROM Subscription s
JOIN Member m ON s.member_id = m.member_id
JOIN MembershipPlan mp ON s.plan_id = mp.plan_id
WHERE 
    LOWER(m.name) LIKE LOWER(%s) OR 
    LOWER(mp.name) LIKE LOWER(%s)
ORDER BY s.subscription_id ASC;

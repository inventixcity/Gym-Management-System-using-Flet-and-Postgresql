SELECT b.name, SUM(mp.fee - (mp.fee * COALESCE(m.discount, 0) / 100)) as total_revenue
FROM Member m
JOIN Branch b ON m.branch_id = b.branch_id
JOIN MembershipPlan mp ON m.membership_plan_id = mp.plan_id
WHERE m.status = 'Active'
GROUP BY b.name;
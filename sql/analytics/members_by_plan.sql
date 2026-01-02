SELECT mp.name, COUNT(m.member_id) as member_count
FROM Member m
JOIN MembershipPlan mp ON m.membership_plan_id = mp.plan_id
GROUP BY mp.name;
SELECT m.*, b.name as branch_name, mp.name as plan_name, mp.fee,
       (mp.fee - (mp.fee * COALESCE(m.discount, 0) / 100)) as paid_amount
FROM Member m
LEFT JOIN Branch b ON m.branch_id = b.branch_id
LEFT JOIN MembershipPlan mp ON m.membership_plan_id = mp.plan_id
WHERE 
    LOWER(m.name) LIKE LOWER(%s) OR 
    LOWER(m.email) LIKE LOWER(%s) OR 
    m.phone LIKE %s
ORDER BY m.member_id ASC;
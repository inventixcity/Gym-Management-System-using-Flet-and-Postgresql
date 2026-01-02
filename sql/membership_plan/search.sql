SELECT * FROM MembershipPlan
WHERE 
    LOWER(name) LIKE LOWER(%s)
ORDER BY plan_id ASC;
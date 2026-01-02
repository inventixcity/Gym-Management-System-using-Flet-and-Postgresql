SELECT p.*, m.name as member_name
FROM Payment p
JOIN Member m ON p.member_id = m.member_id
WHERE 
    LOWER(m.name) LIKE LOWER(%s) OR 
    LOWER(p.transaction_id) LIKE LOWER(%s)
ORDER BY p.payment_id ASC;

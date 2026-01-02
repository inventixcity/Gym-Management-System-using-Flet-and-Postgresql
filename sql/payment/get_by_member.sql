SELECT p.*, m.name as member_name
FROM Payment p
JOIN Member m ON p.member_id = m.member_id
WHERE p.member_id = %s
ORDER BY p.payment_id ASC;

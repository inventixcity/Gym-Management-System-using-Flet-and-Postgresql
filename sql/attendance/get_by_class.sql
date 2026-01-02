SELECT a.*, m.name as member_name
FROM Attendance a
JOIN Member m ON a.member_id = m.member_id
WHERE a.class_id = %s
ORDER BY a.attendance_id ASC;
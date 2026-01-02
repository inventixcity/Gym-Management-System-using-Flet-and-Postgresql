SELECT a.*, m.name as member_name, c.class_name
FROM Attendance a
JOIN Member m ON a.member_id = m.member_id
JOIN Class c ON a.class_id = c.class_id
ORDER BY a.attendance_id ASC;
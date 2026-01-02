SELECT c.class_name, COUNT(a.attendance_id) as attendance_count
FROM Class c
LEFT JOIN Attendance a ON c.class_id = a.class_id
GROUP BY c.class_name
ORDER BY attendance_count DESC
LIMIT 5;
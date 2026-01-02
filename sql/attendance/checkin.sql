INSERT INTO Attendance (class_id, member_id, checkin_time, status)
VALUES (%s, %s, CURRENT_TIMESTAMP, 'Present')
RETURNING attendance_id;
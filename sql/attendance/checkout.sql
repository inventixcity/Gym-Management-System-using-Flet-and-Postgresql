UPDATE Attendance
SET checkout_time = CURRENT_TIMESTAMP, performance_rating = %s, notes = %s
WHERE attendance_id = %s;
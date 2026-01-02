SELECT EXTRACT(HOUR FROM checkin_time) as hour_of_day, COUNT(*) as checkin_count
FROM Attendance
WHERE checkin_time IS NOT NULL
GROUP BY hour_of_day
ORDER BY hour_of_day;
UPDATE Class
SET branch_id = %s, trainer_id = %s, class_name = %s, start_time = %s, end_time = %s, capacity = %s, room_number = %s
WHERE class_id = %s;
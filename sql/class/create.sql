INSERT INTO Class (branch_id, trainer_id, class_name, start_time, end_time, capacity, room_number)
VALUES (%s, %s, %s, %s, %s, %s, %s)
RETURNING class_id;
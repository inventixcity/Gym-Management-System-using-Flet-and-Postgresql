SELECT * FROM Branch
WHERE 
    LOWER(name) LIKE LOWER(%s) OR 
    LOWER(city) LIKE LOWER(%s)
ORDER BY branch_id ASC;
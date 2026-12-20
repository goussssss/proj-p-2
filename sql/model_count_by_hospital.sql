SELECT h.hospital_name,
       COUNT(*) AS device_count
FROM devices d
JOIN product_models pm ON pm.model_id = d.model_id
JOIN hospitals h ON h.hospital_id = d.hospital_id
WHERE LOWER(pm.model_name) = LOWER(%s)
GROUP BY h.hospital_name
ORDER BY device_count DESC, h.hospital_name;
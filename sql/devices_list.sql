SELECT d.device_id::text AS device_id,
       d.serial_number::text AS serial_number,
       pm.model_name,
       h.hospital_name,
       d.device_status
FROM devices d
LEFT JOIN product_models pm ON pm.model_id = d.model_id
LEFT JOIN hospitals h ON h.hospital_id = d.hospital_id
ORDER BY d.serial_number
LIMIT %s;
SELECT d.device_id::text AS device_id,
       d.serial_number::text AS serial_number,
       pm.model_name,
       pm.product_family,
       pm.device_category,
       h.hospital_name,
       dep.department_name,
       d.installation_date::text AS installation_date,
       d.warranty_expiry::text AS warranty_expiry,
       d.device_status,
       NULLIF(d.acquisition_cost_usd::text, '')::float AS acquisition_cost_usd
FROM devices d
LEFT JOIN product_models pm ON pm.model_id = d.model_id
LEFT JOIN hospitals h ON h.hospital_id = d.hospital_id
LEFT JOIN departments dep ON dep.department_id = d.department_id
WHERE d.device_id::text = %s;
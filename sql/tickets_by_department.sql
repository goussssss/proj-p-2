SELECT dep.department_name,
       COUNT(*) AS ticket_count
FROM service_tickets t
JOIN devices d ON d.device_id = t.device_id
JOIN product_models pm ON pm.model_id = d.model_id
JOIN departments dep ON dep.department_id = d.department_id
WHERE LOWER(pm.model_name) = LOWER(%s)
GROUP BY dep.department_name
ORDER BY ticket_count DESC, dep.department_name
LIMIT %s;
SELECT 'departments -> hospitals' AS relation, COUNT(*) AS broken_rows
FROM departments c WHERE NOT EXISTS (SELECT 1 FROM hospitals p WHERE p.hospital_id = c.hospital_id)
UNION ALL
SELECT 'devices -> product_models', COUNT(*)
FROM devices c WHERE NOT EXISTS (SELECT 1 FROM product_models p WHERE p.model_id = c.model_id)
UNION ALL
SELECT 'devices -> hospitals', COUNT(*)
FROM devices c WHERE NOT EXISTS (SELECT 1 FROM hospitals p WHERE p.hospital_id = c.hospital_id)
UNION ALL
SELECT 'devices -> departments', COUNT(*)
FROM devices c WHERE NOT EXISTS (SELECT 1 FROM departments p WHERE p.department_id = c.department_id)
UNION ALL
SELECT 'service_tickets -> devices', COUNT(*)
FROM service_tickets c WHERE NOT EXISTS (SELECT 1 FROM devices p WHERE p.device_id = c.device_id)
UNION ALL
SELECT 'maintenance_records -> devices', COUNT(*)
FROM maintenance_records c WHERE NOT EXISTS (SELECT 1 FROM devices p WHERE p.device_id = c.device_id)
UNION ALL
SELECT 'maintenance_records -> service_tickets', COUNT(*)
FROM maintenance_records c WHERE c.ticket_id IS NOT NULL
AND NOT EXISTS (SELECT 1 FROM service_tickets p WHERE p.ticket_id = c.ticket_id)
UNION ALL
SELECT 'device_events -> devices', COUNT(*)
FROM device_events c WHERE NOT EXISTS (SELECT 1 FROM devices p WHERE p.device_id = c.device_id)
UNION ALL
SELECT 'device_events -> service_tickets', COUNT(*)
FROM device_events c WHERE c.ticket_id IS NOT NULL
AND NOT EXISTS (SELECT 1 FROM service_tickets p WHERE p.ticket_id = c.ticket_id)
UNION ALL
SELECT 'downtime_records -> devices', COUNT(*)
FROM downtime_records c WHERE NOT EXISTS (SELECT 1 FROM devices p WHERE p.device_id = c.device_id)
UNION ALL
SELECT 'downtime_records -> service_tickets', COUNT(*)
FROM downtime_records c WHERE c.ticket_id IS NOT NULL
AND NOT EXISTS (SELECT 1 FROM service_tickets p WHERE p.ticket_id = c.ticket_id)
UNION ALL
SELECT 'engineering_actions -> service_tickets', COUNT(*)
FROM engineering_actions c WHERE NOT EXISTS (SELECT 1 FROM service_tickets p WHERE p.ticket_id = c.ticket_id);
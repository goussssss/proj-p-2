SELECT m.maintenance_id::text AS maintenance_id,
       m.maintenance_type,
       m.scheduled_date::text AS scheduled_date,
       m.performed_at::text AS performed_at,
       m.next_due_date::text AS next_due_date,
       m.maintenance_status,
       m.outcome,
       NULLIF(m.maintenance_cost_usd::text, '')::float AS maintenance_cost_usd
FROM maintenance_records m
WHERE m.device_id::text = %s
ORDER BY m.scheduled_date DESC;
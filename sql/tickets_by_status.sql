SELECT COALESCE(ticket_status::text, 'Unknown') AS label,
       COUNT(*) AS ticket_count
FROM service_tickets
GROUP BY label
ORDER BY ticket_count DESC, label;
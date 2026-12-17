--ticket resolution time and SLA status

USE helpdesk_db;

SELECT t.ticket_id, t.raised_by, t.priority, t.opened_at, t.resolved_at, ROUND(TIMESTAMPDIFF(MINUTE, t.opened_at, t.resolved_at) / 60, 2) AS resolution_hours,
    CASE
        WHEN t.resolved_at IS NOT NULL AND TIMESTAMPDIFF(MINUTE, t.opened_at, t.resolved_at) <= s.hours * 60 THEN 'MET'
        WHEN t.resolved_at IS NOT NULL THEN 'BREACHED'
        WHEN '2026-12-16 18:00:00' > DATE_ADD(t.opened_at, INTERVAL s.hours HOUR) THEN 'OVERDUE'
        ELSE 'WITHIN SLA'
    END AS sla_status
FROM tickets t JOIN sla s ON t.priority = s.priority;


-- Listing 18.1 — Inspect recent app errors in persistent telemetry
-- Building Production Agentic Solutions on Databricks, January 2027 edition
-- Chapter 18, Section 18.3 Operate Databricks Apps and MLflow Together

SELECT time, service_name, trace_id, severity_text
FROM ops_prod.agent_telemetry.otel_logs
WHERE service_name = 'book-claims-prod'
  AND severity_text = 'ERROR'
  AND time >= current_timestamp() - INTERVAL 1 HOUR
ORDER BY time DESC
LIMIT 100;

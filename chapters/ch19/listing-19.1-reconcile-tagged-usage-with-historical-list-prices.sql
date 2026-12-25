-- Listing 19.1 — Reconcile tagged usage with historical list prices
-- Building Production Agentic Solutions on Databricks, January 2027 edition
-- Chapter 19, Section 19.4 Establish Cost Attribution on Databricks

SELECT
  u.usage_date, u.sku_name, u.usage_unit,
  SUM(u.usage_quantity) AS net_quantity,
  COUNT(*) - COUNT(p.sku_name) AS unpriced_records,
  CASE WHEN COUNT(*) = COUNT(p.sku_name)
    THEN SUM(u.usage_quantity * p.pricing.effective_list.default)
    ELSE NULL
  END AS estimated_list_usd
FROM system.billing.usage u
LEFT JOIN system.billing.list_prices p
  ON u.account_id = p.account_id
  AND u.sku_name = p.sku_name
  AND u.cloud = p.cloud
  AND u.usage_unit = p.usage_unit
  AND p.currency_code = 'USD'
  AND u.usage_start_time >= p.price_start_time
  AND (p.price_end_time IS NULL
       OR (u.usage_start_time < p.price_end_time
           AND u.usage_end_time <= p.price_end_time))
WHERE u.usage_date >= current_date() - INTERVAL 7 DAYS
  AND u.custom_tags['book_project'] = 'claims'
GROUP BY u.usage_date, u.sku_name, u.usage_unit
ORDER BY u.usage_date, u.sku_name;

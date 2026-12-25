# Listing 18.4 — Keep uncertainty and missing monitoring explicit
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 18, Section 18.6 Practical Example Calculate Task Reliability and Decide Attention

def attention(summary, tasks, heartbeat_at, now):
    if any(task.action_unknown for task in tasks):
        return "PAGE_RECONCILIATION"
    if not 0 <= now - heartbeat_at <= 60:
        return "MONITORING_UNKNOWN"
    if summary["total"] == 0:
        return "INSUFFICIENT_DATA"
    if summary["total"] >= 20 and summary["burn"] >= 10:
        return "PAGE_RELIABILITY"
    if summary["bad"]:
        return "REVIEW_RELIABILITY"
    return "OK"

# Listing 8.3 — Response shape and freshness check
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 8, Section 8.5 Validate Sources Before Applying the Rule

def packet(outcome, reason, citation=None):
    return {
        "outcome": outcome, "reason": reason,
        "citation": citation, "draft": None,
        "missing_documents": [],
    }


def fresh(value, now):
    try:
        observed = datetime.fromisoformat(value)
        age = now - observed
        return timedelta(0) <= age <= timedelta(hours=24)
    except (TypeError, ValueError):
        return False

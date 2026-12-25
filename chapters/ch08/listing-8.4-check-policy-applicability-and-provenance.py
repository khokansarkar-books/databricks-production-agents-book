# Listing 8.4 — Check policy applicability and provenance
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 8, Section 8.5 Validate Sources Before Applying the Rule

def valid_policy(claim, policy):
    try:
        applicable = (
            policy["approved"] is True
            and policy["policy_id"] == claim["policy_id"]
            and policy["version"] == claim["policy_version"]
            and policy["product"] == claim["product"]
            and claim["region"] in policy["regions"]
            and date.fromisoformat(policy["effective_from"])
            <= date.fromisoformat(claim["loss_date"])
            < date.fromisoformat(policy["effective_to"])
        )
        intact = (
            policy["rule_id"] == "REVIEW_DOCS_V1"
            and policy["excerpt"] == QUOTE
            and policy["source_hash"]
            == sha256(policy["excerpt"].encode()).hexdigest()
        )
        return applicable and intact
    except (KeyError, TypeError, ValueError):
        return False

# Listing 8.5 — Prepare the evidence-backed outcome
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 8, Section 8.6 Assemble the Review Packet

def prepare_review(session, claim_id, ports, now):
    try:
        claim = ports.read("claim", claim_id, session)
        if not fresh(claim["observed_at"], now):
            return packet("HUMAN_REVIEW", "STALE_CLAIM")
        if claim["workflow_status"] not in {
            "NEEDS_INFORMATION", "READY_FOR_REVIEW"
        }:
            return packet("HUMAN_REVIEW", "UNSUPPORTED_STATE")
        policy = ports.read("policy", claim_id, session)
        if not valid_policy(claim, policy):
            return packet("HUMAN_REVIEW", "POLICY_NOT_VERIFIED")
        inventory = ports.read("inventory", claim_id, session)
    except PermissionError:
        return packet("UNAVAILABLE", "NOT_AVAILABLE")
    except (TimeoutError, ConnectionError):
        return packet("UNAVAILABLE", "DEPENDENCY_UNAVAILABLE")

    if (inventory["claim_id"] != claim_id
            or inventory["complete"] is not True
            or not fresh(inventory["observed_at"], now)):
        return packet("HUMAN_REVIEW", "INVENTORY_NOT_VERIFIED")
    if claim["exception_state"] != "CONFIRMED_NONE":
        return packet("HUMAN_REVIEW", "EXCEPTION_REQUIRES_REVIEW")
    citation = {key: policy[key] for key in (
        "evidence_id", "source_uri", "page", "source_hash"
    )}
    citation["quote"] = policy["excerpt"]
    if "repair_estimate" in inventory["accepted_types"]:
        return packet("READY_FOR_REVIEW", "DOCS_PRESENT", citation)
    result = packet("NEEDS_INFORMATION", "ESTIMATE_MISSING", citation)
    result["missing_documents"] = ["repair_estimate"]
    result["draft"] = {
        "body": "Please provide a repair estimate for review.",
        "delivery": "NOT_SENT", "requires_review": True,
    }
    return result

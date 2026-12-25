"""Project One: insurance claims assistant.

Assembled from Chapter 8 Listings 8.1 to 8.7 of
"Building Production Agentic Solutions on Databricks" (January 2027 edition)
by Khokan Sarkar. Runs locally with the Python standard library and fictional data.
Run: python ch08_claims_assistant.py
"""


# ---- Listing 8.1 — Trusted session and fictional evidence ------------------

from copy import deepcopy
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from hashlib import sha256

@dataclass(frozen=True)
class Session:
    principal: str
    regions: tuple[str, ...]

NOW = datetime(2026, 10, 30, 9, 10, tzinfo=timezone.utc)
QUOTE = (
    "Review requires a repair estimate. "
    "Exceptions require an authorized reviewer."
)
FIXTURE = {
    "claim": {
        "claim_id": "CLM-1001", "region": "WEST",
        "product": "MOTOR", "policy_id": "P100",
        "policy_version": "3", "loss_date": "2026-10-20",
        "workflow_status": "NEEDS_INFORMATION",
        "exception_state": "CONFIRMED_NONE",
        "observed_at": "2026-10-30T09:00:00+00:00",
    },
    "inventory": {
        "claim_id": "CLM-1001", "complete": True,
        "accepted_types": ("claim_form", "incident_report"),
        "observed_at": "2026-10-30T09:05:00+00:00",
    },
    "policy": {
        "policy_id": "P100", "version": "3",
        "product": "MOTOR", "regions": ("WEST",),
        "effective_from": "2026-04-01",
        "effective_to": "2027-04-01", "approved": True,
        "rule_id": "REVIEW_DOCS_V1", "excerpt": QUOTE,
        "evidence_id": "P100-v3-section-4.2",
        "source_uri": "fixture://policies/P100/v3", "page": 7,
        "source_hash": sha256(QUOTE.encode()).hexdigest(),
    },
}


# ---- Listing 8.2 — A bounded fixture adapter -------------------------------

class FixturePorts:
    def __init__(self, data):
        self.data = deepcopy(data)
        self.calls = []

    def read(self, tool, claim_id, session):
        if tool not in {"claim", "inventory", "policy"}:
            raise ValueError("Unknown tool")
        if len(self.calls) >= 3:
            raise RuntimeError("Tool budget exceeded")
        self.calls.append(tool)
        claim = self.data["claim"]
        if (claim_id != claim["claim_id"]
                or claim["region"] not in session.regions):
            raise PermissionError("Unavailable through this path")
        return deepcopy(self.data[tool])


# ---- Listing 8.3 — Response shape and freshness check ----------------------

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


# ---- Listing 8.4 — Check policy applicability and provenance ---------------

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


# ---- Listing 8.5 — Prepare the evidence-backed outcome ---------------------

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


# ---- Listing 8.6 — Run the successful missing-document path ----------------

west = Session("specialist-west", ("WEST",))
ports = FixturePorts(FIXTURE)
result = prepare_review(west, "CLM-1001", ports, NOW)
assert result["outcome"] == "NEEDS_INFORMATION"
assert result["missing_documents"] == ["repair_estimate"]
assert result["draft"]["delivery"] == "NOT_SENT"
assert result["draft"]["requires_review"] is True
assert result["citation"]["quote"] == QUOTE
assert ports.calls == ["claim", "policy", "inventory"]


# ---- Listing 8.7 — Exercise the main review boundaries ---------------------

def evaluate_fixture(data, session=west, claim_id="CLM-1001"):
    return prepare_review(session, claim_id, FixturePorts(data), NOW)

ready = deepcopy(FIXTURE)
ready["inventory"]["accepted_types"] += ("repair_estimate",)
assert evaluate_fixture(ready)["outcome"] == "READY_FOR_REVIEW"

incomplete = deepcopy(FIXTURE)
incomplete["inventory"]["complete"] = False
assert evaluate_fixture(incomplete)["reason"] == "INVENTORY_NOT_VERIFIED"

exception = deepcopy(FIXTURE)
exception["claim"]["exception_state"] = "UNRESOLVED"
assert evaluate_fixture(exception)["outcome"] == "HUMAN_REVIEW"

wrong_version = deepcopy(FIXTURE)
wrong_version["policy"]["version"] = "2"
assert evaluate_fixture(wrong_version)["reason"] == "POLICY_NOT_VERIFIED"

east = Session("specialist-east", ("EAST",))
denied = evaluate_fixture(FIXTURE, east)
unknown = evaluate_fixture(FIXTURE, west, "CLM-9999")
assert denied == unknown
assert denied["citation"] is None and denied["draft"] is None

print("Project One: insurance claims assistant: checks passed")

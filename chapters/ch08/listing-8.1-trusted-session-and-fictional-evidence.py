# Listing 8.1 — Trusted session and fictional evidence
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 8, Section 8.4 Build the Local Fixtures and Tool Boundary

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

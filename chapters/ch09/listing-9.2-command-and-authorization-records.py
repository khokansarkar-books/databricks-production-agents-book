# Listing 9.2 — Command and authorization records
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 9, Section 9.7 Lab Implement the Controlled Dispatch Boundary

from dataclasses import asdict, dataclass, replace
from hashlib import sha256
import json

@dataclass(frozen=True)
class Caller:
    tenant: str
    principal: str
    claim_ids: tuple[str, ...]
    can_send: bool

@dataclass(frozen=True)
class Command:
    action_id: str
    tenant: str
    claim_id: str
    recipient_ref: str
    body: str
    claim_version: str
    evidence_version: str


def fingerprint(command):
    data = asdict(command)
    data.pop("action_id")
    encoded = json.dumps(data, sort_keys=True, separators=(",", ":"))
    return sha256(encoded.encode()).hexdigest()


def response(status, receipt=None):
    return {"status": status, "receipt": receipt}

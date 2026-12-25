"""Controlled dispatch with approval and lost-reply recovery.

Assembled from Chapter 9 Listings 9.2 to 9.6 of
"Building Production Agentic Solutions on Databricks" (January 2027 edition)
by Khokan Sarkar. Runs locally with the Python standard library and fictional data.
Run: python ch09_controlled_actions.py
"""


# ---- Listing 9.2 — Command and authorization records -----------------------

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


# ---- Listing 9.3 — Simulate acceptance followed by a timeout ---------------

class FakeProvider:
    def __init__(self):
        self.records = {}
        self.lose_reply_once = True
        self.submissions = 0

    def submit(self, command, payload_hash):
        self.submissions += 1
        key = (command.tenant, command.action_id)
        if key in self.records:
            saved_hash, receipt = self.records[key]
            if saved_hash != payload_hash:
                raise ValueError("Duplicate key payload conflict")
            return receipt
        receipt = f"accepted-{len(self.records) + 1}"
        self.records[key] = (payload_hash, receipt)
        if self.lose_reply_once:
            self.lose_reply_once = False
            raise TimeoutError("Acknowledgement lost")
        return receipt

    def lookup(self, command, payload_hash):
        saved = self.records.get((command.tenant, command.action_id))
        if saved is None or saved[0] != payload_hash:
            return None
        return saved[1]


# ---- Listing 9.4 — Check approval and execution preconditions --------------

def permitted(command, caller):
    return (
        command.tenant == caller.tenant
        and command.claim_id in caller.claim_ids
        and caller.can_send is True
    )


def approved(command, caller, approval, now):
    return (
        approval is not None
        and approval["approved"] is True
        and approval["principal"] == caller.principal
        and approval["fingerprint"] == fingerprint(command)
        and now < approval["expires_at"]
    )


def unchanged(command, current):
    return (
        command.claim_version == current["claim_version"]
        and command.evidence_version == current["evidence_version"]
        and command.recipient_ref == current["recipient_ref"]
    )


# ---- Listing 9.5 — Submit once and reconcile uncertain outcomes ------------

def dispatch(action_id, caller, commands, approvals,
             ledger, provider, current, now):
    command = commands.get(action_id)
    if command is None or not permitted(command, caller):
        return response("DENIED")
    key = (command.tenant, action_id)
    payload_hash = fingerprint(command)
    previous = ledger.get(key)
    if previous is not None:
        if previous["fingerprint"] != payload_hash:
            return response("CONFLICT")
        if previous["status"] == "ACCEPTED":
            return response("ACCEPTED", previous["receipt"])
        receipt = provider.lookup(command, payload_hash)
        if receipt is None:
            return response("UNKNOWN")
        previous.update(status="ACCEPTED", receipt=receipt)
        return response("ACCEPTED", receipt)
    if not approved(command, caller, approvals.get(key), now):
        return response("DENIED")
    if not unchanged(command, current):
        return response("STALE")
    record = {"fingerprint": payload_hash,
              "status": "SUBMITTING", "receipt": None}
    ledger[key] = record
    try:
        receipt = provider.submit(command, payload_hash)
    except (TimeoutError, ConnectionError):
        record["status"] = "UNKNOWN"
        return response("UNKNOWN")
    record.update(status="ACCEPTED", receipt=receipt)
    return response("ACCEPTED", receipt)


# ---- Listing 9.6 — Verify lost-reply recovery and duplicate handling -------

command = Command(
    "ACT-1001", "TENANT-A", "CLM-1001", "CONTACT-1001-v2",
    "Please provide a repair estimate for review.",
    "claim-v42", "P100-v3-evidence-1",
)
caller = Caller("TENANT-A", "specialist-west", ("CLM-1001",), True)
commands = {command.action_id: command}
key = (command.tenant, command.action_id)
approvals = {key: {
    "approved": True, "principal": caller.principal,
    "fingerprint": fingerprint(command), "expires_at": 200,
}}
current = {
    "claim_version": command.claim_version,
    "evidence_version": command.evidence_version,
    "recipient_ref": command.recipient_ref,
}
ledger, provider = {}, FakeProvider()
first = dispatch("ACT-1001", caller, commands, approvals,
                 ledger, provider, current, 100)
assert first["status"] == "UNKNOWN"
second = dispatch("ACT-1001", caller, commands, approvals,
                  ledger, provider, current, 100)
third = dispatch("ACT-1001", caller, commands, approvals,
                 ledger, provider, current, 100)
assert second == third and second["status"] == "ACCEPTED"
assert provider.submissions == 1 and len(provider.records) == 1

print("Controlled dispatch with approval and lost-reply recovery: checks passed")

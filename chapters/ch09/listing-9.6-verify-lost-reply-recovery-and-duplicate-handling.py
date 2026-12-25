# Listing 9.6 — Verify lost-reply recovery and duplicate handling
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 9, Section 9.7 Lab Implement the Controlled Dispatch Boundary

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

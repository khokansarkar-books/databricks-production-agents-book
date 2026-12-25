# Listing 9.4 — Check approval and execution preconditions
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 9, Section 9.7 Lab Implement the Controlled Dispatch Boundary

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

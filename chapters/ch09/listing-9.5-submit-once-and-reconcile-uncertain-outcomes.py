# Listing 9.5 — Submit once and reconcile uncertain outcomes
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 9, Section 9.7 Lab Implement the Controlled Dispatch Boundary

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

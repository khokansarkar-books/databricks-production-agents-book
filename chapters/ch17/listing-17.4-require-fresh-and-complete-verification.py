# Listing 17.4 — Require fresh and complete verification
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 17, Section 17.7 Practical Example Verify the Intended Release

def verify(observed, deployment, target, release,
           started, deadline, now):
    if not started <= now < deadline:
        return "FAIL"
    if observed.target != target:
        return "FAIL"
    if observed.deployment != deployment:
        return "WAIT"
    if not started <= observed.checked_at <= now:
        return "WAIT"
    if observed.state == "FAILED":
        return "FAIL"
    if observed.state != "RUNNING":
        return "WAIT"
    if observed.release != release:
        return "FAIL"
    names = [probe.name for probe in observed.probes]
    if len(names) != len(set(names)):
        return "FAIL"
    if set(names) - REQUIRED:
        return "FAIL"
    pending = set(names) != REQUIRED
    for probe in observed.probes:
        if (probe.deployment != deployment
                or not started <= probe.checked_at <= now):
            pending = True
            continue
        if type(probe.passed) is not bool or not probe.passed:
            return "FAIL"
    return "WAIT" if pending else "VERIFIED"

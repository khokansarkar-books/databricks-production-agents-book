"""Fresh and complete deployment verification.

Assembled from Chapter 17 Listings 17.3 to 17.5 of
"Building Production Agentic Solutions on Databricks" (January 2027 edition)
by Khokan Sarkar. Runs locally with the Python standard library and fictional data.
Run: python ch17_deployment_verification.py
"""


# ---- Listing 17.3 — Define normalized deployment evidence ------------------

from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Probe:
    name: str
    deployment: str
    checked_at: int
    passed: bool

@dataclass(frozen=True)
class Observation:
    deployment: str
    target: str
    release: str
    state: str
    checked_at: int
    probes: tuple[Probe, ...]

REQUIRED = frozenset({"ready", "claims_task", "denial"})


# ---- Listing 17.4 — Require fresh and complete verification ----------------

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


# ---- Listing 17.5 — Test healthy, stale, and failed observations -----------

started, deadline, now = 1000, 1300, 1050
probes = tuple(Probe(name, "deploy-17", 1040, True)
               for name in sorted(REQUIRED))
healthy = Observation("deploy-17", "prod", "claims-r17",
                      "RUNNING", 1045, probes)

def check(observed=healthy, clock=now):
    return verify(observed, "deploy-17", "prod", "claims-r17",
                  started, deadline, clock)

assert check() == "VERIFIED"
assert check(replace(healthy, state="STARTING")) == "WAIT"
assert check(replace(healthy, deployment="deploy-16")) == "WAIT"
assert check(replace(healthy, release="claims-r16")) == "FAIL"
assert check(replace(healthy, target="staging")) == "FAIL"
assert check(replace(healthy, probes=probes[:-1])) == "WAIT"
assert check(replace(healthy, probes=probes + probes[:1])) == "FAIL"
stale = (replace(probes[0], checked_at=999),) + probes[1:]
assert check(replace(healthy, probes=stale)) == "WAIT"
failed = (replace(probes[0], passed=False),) + probes[1:]
assert check(replace(healthy, probes=failed)) == "FAIL"
assert check(replace(healthy, probes=failed[:1])) == "FAIL"
assert check(replace(healthy, state="FAILED")) == "FAIL"
assert check(clock=deadline) == "FAIL"
print("Deployment verification checks passed")

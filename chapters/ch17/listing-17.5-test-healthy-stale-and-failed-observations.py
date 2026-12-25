# Listing 17.5 — Test healthy, stale, and failed observations
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 17, Section 17.7 Practical Example Verify the Intended Release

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

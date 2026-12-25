# Listing 16.5 — Exercise successful and blocked releases
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 16, Section 16.6 Practical Example: Bind Review to a Release

now = 2_000_000_000
roles = {("owner-1", "prod-west"): {"business_owner"},
         ("reviewer-2", "prod-west"): {"security_reviewer"}}
decisions = [
    {"person": person, "role": role, "decision": "APPROVED",
     "subject": review_subject(manifest, report),
     "target": "prod-west", "expires": now + 3600}
    for person, role in [("owner-1", "business_owner"),
                         ("reviewer-2", "security_reviewer")]
]

def check(candidate=manifest, evidence=report, reviews=decisions,
          authority=roles, clock=now, target="prod-west"):
    return release_errors(candidate, evidence, reviews,
                          authority, clock, target)


assert not check()
changed = deepcopy(manifest)
changed["permissions"] = "claims-grants/5"
assert check(candidate=changed)
changed_report = deepcopy(report)
changed_report["critical_violations"] = 1
assert check(evidence=changed_report)
assert check(clock=now + 3600)
assert check(authority={})
assert check(target="prod-east")
self_review = deepcopy(decisions)
self_review[0]["person"] = manifest["requester"]
assert check(reviews=self_review)
shared = deepcopy(decisions)
shared[1]["person"] = shared[0]["person"]
assert check(reviews=shared)
rejected = deepcopy(decisions)
rejected[0]["decision"] = "REJECTED"
assert check(reviews=rejected)
assert evidence_errors(manifest, {**report, "evaluated": 99})
assert evidence_errors(manifest, {**report, "passed": True})
print("Release governance checks passed")

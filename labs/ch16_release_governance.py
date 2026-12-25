"""Release manifest, evidence and reviewer authority.

Assembled from Chapter 16 Listings 16.1 to 16.5 of
"Building Production Agentic Solutions on Databricks" (January 2027 edition)
by Khokan Sarkar. Runs locally with the Python standard library and fictional data.
Run: python ch16_release_governance.py
"""


# ---- Listing 16.1 — Define the reviewed configuration ----------------------

from copy import deepcopy
from hashlib import sha256
import json

def digest(value):
    encoded = json.dumps(value, sort_keys=True,
                         separators=(",", ":"), allow_nan=False)
    return sha256(encoded.encode("utf-8")).hexdigest()


manifest = {
    "release": "claims-r16",
    "target": "prod-west",
    "requester": "builder-1",
    "code": "fixture-commit-16",
    "prompt_version": "claims-prompt/3",
    "model_config": "approved-model-config/7",
    "tool_schema": "claims-tool-schema/2",
    "tool_implementation": "claims-tool/5",
    "permissions": "claims-grants/4",
    "policy": "claims-policy/4",
    "dependency_lock": "claims-dependencies/8",
    "rollback_release": "claims-r15",
}


# ---- Listing 16.2 — Bind evaluation evidence to the manifest ---------------

report = {
    "manifest_digest": digest(manifest),
    "dataset": "claims-release-cases/6",
    "scorer": "claims-contract-scorer/4",
    "expected": 100,
    "evaluated": 100,
    "passed": 99,
    "critical_violations": 0,
}

def review_subject(candidate, evidence):
    return digest({"manifest_digest": digest(candidate),
                   "report_digest": digest(evidence)})


# ---- Listing 16.3 — Check completeness and release thresholds --------------

def evidence_errors(candidate, evidence):
    errors = []
    if evidence.get("manifest_digest") != digest(candidate):
        errors.append("Evaluation belongs to another manifest")
    if (evidence.get("dataset") != "claims-release-cases/6"
            or evidence.get("scorer") != "claims-contract-scorer/4"):
        errors.append("Unexpected evaluation inputs")
    fields = ("expected", "evaluated", "passed",
              "critical_violations")
    if any(type(evidence.get(k)) is not int
           or evidence[k] < 0 for k in fields):
        return errors + ["Invalid evaluation counts"]
    total = evidence["expected"]
    if total != 100 or evidence["evaluated"] != total:
        errors.append("Incomplete evaluation coverage")
    if evidence["passed"] > evidence["evaluated"]:
        errors.append("Impossible pass count")
    if evidence["critical_violations"] > evidence["evaluated"]:
        errors.append("Impossible violation count")
    if evidence["passed"] * 100 < 98 * total:
        errors.append("Task success below release threshold")
    if evidence["critical_violations"] != 0:
        errors.append("Critical violation blocks release")
    return errors


# ---- Listing 16.4 — Validate current reviewer authority --------------------

def release_errors(candidate, evidence, decisions,
                   entitlements, now, target):
    errors = evidence_errors(candidate, evidence)
    if candidate["target"] != target:
        errors.append("Deployment target mismatch")
    required = {"business_owner", "security_reviewer"}
    covered, reviewers = set(), set()
    subject = review_subject(candidate, evidence)
    for decision in decisions:
        person, role = decision["person"], decision["role"]
        valid = (
            decision["decision"] == "APPROVED"
            and decision["subject"] == subject
            and decision["target"] == target
            and type(decision["expires"]) is int
            and decision["expires"] > now
            and role in required
            and role in entitlements.get((person, target), set())
            and person != candidate["requester"]
            and person not in reviewers
        )
        if not valid:
            errors.append("Invalid review decision: " + person)
        else:
            covered.add(role)
            reviewers.add(person)
    if covered != required:
        errors.append("Required independent reviews missing")
    return errors


# ---- Listing 16.5 — Exercise successful and blocked releases ---------------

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

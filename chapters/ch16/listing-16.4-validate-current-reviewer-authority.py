# Listing 16.4 — Validate current reviewer authority
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 16, Section 16.6 Practical Example: Bind Review to a Release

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

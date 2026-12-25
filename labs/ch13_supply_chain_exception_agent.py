"""Project Two: supply-chain exception agent.

Assembled from Chapter 13 Listings 13.1 to 13.6 of
"Building Production Agentic Solutions on Databricks" (January 2027 edition)
by Khokan Sarkar. Runs locally with the Python standard library and fictional data.
Run: python ch13_supply_chain_exception_agent.py
"""


# ---- Listing 13.1 — Define the scenario and time parser --------------------

from datetime import datetime, timedelta
from hashlib import sha256
import json

def at(value):
    result = datetime.fromisoformat(value)
    if result.tzinfo is None:
        raise ValueError("timezone required")
    return result


NOW = at("2026-10-30T12:00:00+00:00")
case = {"tenant": "WEST", "exception": "EX-2001",
        "order": "SO-2001", "sku": "SKU-A100", "uom": "EA",
        "currency": "USD", "required": 120, "local": 30,
        "destination": "DC-A", "version": "case-v4",
        "due": "2026-11-02T18:00:00+00:00"}


# ---- Listing 13.2 — Create a versioned source bundle -----------------------

supply = {"tenant": "WEST", "sku": "SKU-A100", "uom": "EA",
          "currency": "USD", "version": "supply-v7",
          "observed": "2026-10-30T11:30:00+00:00",
          "quote_expires": "2026-10-30T13:00:00+00:00",
          "transfer_site": "DC-B", "transfer_cap": 50,
          "supplier": "SUP-2", "supplier_cap": 90,
          "transfer_quote": "TQ-8", "supplier_quote": "SQ-9",
          "transfer_eta": "2026-11-01T16:00:00+00:00",
          "supplier_eta": "2026-11-02T16:00:00+00:00",
          "transfer_cents": 300, "supplier_cents": 500,
          "supplier_fee_cents": 10000}

def check(case, supply, now):
    for key in ("tenant", "sku", "uom", "currency"):
        if case[key] != supply[key]:
            raise ValueError("inconsistent " + key)
    age = now - at(supply["observed"])
    if age < timedelta(0) or age > timedelta(hours=4):
        raise ValueError("source freshness requires review")
    if now >= at(supply["quote_expires"]):
        raise ValueError("quote expired")
    for key in ("required", "local"):
        if type(case[key]) is not int or case[key] < 0:
            raise ValueError("invalid quantity")
    for key in ("transfer_cap", "supplier_cap", "transfer_cents",
                "supplier_cents", "supplier_fee_cents"):
        if type(supply[key]) is not int or supply[key] < 0:
            raise ValueError("invalid capacity or price")


# ---- Listing 13.3 — Calculate the named candidate plans --------------------

def options(case, supply, now):
    gap = max(0, case["required"] - case["local"])
    transfer = min(gap, supply["transfer_cap"])
    recipes = [("keep", 0, 0), ("transfer", transfer, 0),
               ("supplier", 0, gap),
               ("split", transfer, gap - transfer)]
    results = []
    for name, t_qty, s_qty in recipes:
        arrivals = [now]
        if t_qty:
            arrivals.append(at(supply["transfer_eta"]))
        if s_qty:
            arrivals.append(at(supply["supplier_eta"]))
        cost = t_qty * supply["transfer_cents"]
        cost += s_qty * supply["supplier_cents"]
        cost += supply["supplier_fee_cents"] if s_qty else 0
        feasible = (t_qty <= supply["transfer_cap"]
                    and s_qty <= supply["supplier_cap"]
                    and max(arrivals) <= at(case["due"]))
        results.append({"name": name, "transfer": t_qty,
                        "supplier": s_qty, "cost_cents": cost,
                        "uncovered": max(0, gap-t_qty-s_qty),
                        "feasible": feasible})
    return results


# ---- Listing 13.4 — Select a proposal within the policy ceiling ------------

def recommend(case, supply, now, budget_cents=50000):
    check(case, supply, now)
    if case["local"] >= case["required"]:
        return {"status": "NO_SHORTFALL"}
    candidates = options(case, supply, now)
    eligible = [p for p in candidates if p["feasible"]
                and p["uncovered"] == 0
                and p["cost_cents"] <= budget_cents]
    if not eligible:
        return {"status": "HANDOFF", "candidates": candidates}
    best = min(eligible, key=lambda p: (p["cost_cents"], p["name"]))
    return {"status": "WAITING_REVIEW", "plan": best,
            "candidates": candidates}


# ---- Listing 13.5 — Bind the proposed actions into an intent ---------------

def make_intent(case, supply, result):
    if result["status"] != "WAITING_REVIEW":
        raise ValueError("no reviewable proposal")
    plan = result["plan"]
    intent = {"tenant": case["tenant"], "exception": case["exception"],
              "order": case["order"], "sku": case["sku"],
              "uom": case["uom"], "currency": case["currency"],
              "destination": case["destination"],
              "case_version": case["version"],
              "source_version": supply["version"],
              "policy": "supply-v1", "due": case["due"],
              "valid_until": supply["quote_expires"],
              "transfer_site": supply["transfer_site"],
              "supplier": supply["supplier"],
              "transfer_quote": supply["transfer_quote"],
              "supplier_quote": supply["supplier_quote"],
              "transfer_qty": plan["transfer"],
              "supplier_qty": plan["supplier"],
              "max_incremental_cents": plan["cost_cents"]}
    encoded = json.dumps(intent, sort_keys=True,
                         separators=(",", ":"), allow_nan=False)
    return intent, sha256(encoded.encode("utf-8")).hexdigest()


# ---- Listing 13.6 — Test arithmetic and decision boundaries ----------------

def must_reject(call):
    try:
        call()
    except ValueError:
        return
    raise AssertionError("invalid evidence accepted")


result = recommend(case, supply, NOW)
assert result["status"] == "WAITING_REVIEW"
plan = result["plan"]
assert (plan["transfer"], plan["supplier"]) == (50, 40)
assert plan["cost_cents"] == 45000 and plan["uncovered"] == 0
assert case["local"] + plan["transfer"] + plan["supplier"] == 120
assert recommend(case, supply, NOW, 40000)["status"] == "HANDOFF"
limited = dict(supply, supplier_cap=30)
assert recommend(case, limited, NOW)["status"] == "HANDOFF"
late = dict(supply, supplier_eta="2026-11-03T16:00:00+00:00")
assert recommend(case, late, NOW)["status"] == "HANDOFF"
must_reject(lambda: recommend(case, dict(supply, tenant="EAST"), NOW))
must_reject(lambda: recommend(case, dict(supply, uom="CASE"), NOW))
must_reject(lambda: recommend(case, supply, NOW + timedelta(hours=1)))
stale = dict(supply, observed="2026-10-30T06:00:00+00:00")
must_reject(lambda: recommend(case, stale, NOW))
intent, bound_hash = make_intent(case, supply, result)
assert len(bound_hash) == 64 and intent["max_incremental_cents"] == 45000
assert make_intent(case, supply, result)[1] == bound_hash
changed = dict(case, destination="DC-C")
assert make_intent(changed, supply, result)[1] != bound_hash
print("Supply-chain planning checks passed")

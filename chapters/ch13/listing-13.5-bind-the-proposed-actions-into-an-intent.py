# Listing 13.5 — Bind the proposed actions into an intent
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 13, Section 13.6 Lab Build the Planning Baseline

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

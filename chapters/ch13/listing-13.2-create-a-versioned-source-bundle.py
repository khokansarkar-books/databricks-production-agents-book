# Listing 13.2 — Create a versioned source bundle
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 13, Section 13.6 Lab Build the Planning Baseline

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

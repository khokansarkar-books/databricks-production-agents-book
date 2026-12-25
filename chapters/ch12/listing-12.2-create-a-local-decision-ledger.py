# Listing 12.2 — Create a local decision ledger
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 12, Section 12.6 Lab Record a Bounded Approval Decision

db = sqlite3.connect(":memory:")
db.row_factory = sqlite3.Row
db.executescript("""
CREATE TABLE reviews (
  id TEXT PRIMARY KEY, tenant TEXT NOT NULL,
  requester TEXT NOT NULL, intent_json TEXT NOT NULL,
  intent_hash TEXT NOT NULL, policy TEXT NOT NULL,
  expires INTEGER NOT NULL, revision INTEGER NOT NULL,
  status TEXT NOT NULL, reviewer TEXT, decision_id TEXT
);
CREATE TABLE audit (
  decision_id TEXT PRIMARY KEY, review_id TEXT NOT NULL,
  actor TEXT NOT NULL, decision TEXT NOT NULL,
  decided_at INTEGER NOT NULL, reason TEXT NOT NULL
);
""")
intent = {"tenant": "WEST", "claim": "CLM-1001",
          "action": "request_documents", "version": 1,
          "contact_ref": "portal-contact-1",
          "message": "Please upload the listed repair documents.",
          "document_types": ["repair_estimate"]}
with db:
    db.execute("INSERT INTO reviews VALUES "
               "(?,?,?,?,?,?,?,?,?,?,?)",
               ("review-1", "WEST", "requester-1", encode(intent),
                digest(intent), "claims-v1", 100, 0,
                "PENDING", None, None))

# Listing 20.3 — Simulate an independently committed payment action
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 20, Section 20.4 Implement the Local Resolution Kernel

class Payments:
    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.execute("CREATE TABLE IF NOT EXISTS balances "
                        "(payment TEXT PRIMARY KEY, remaining INTEGER)")
        self.db.execute("CREATE TABLE IF NOT EXISTS refunds "
                        "(key TEXT PRIMARY KEY, digest TEXT, receipt TEXT)")
        with self.db:
            for case in CASES.values():
                self.db.execute("INSERT OR IGNORE INTO balances VALUES (?,?)",
                                (case.payment, case.cents))

    def lookup(self, intent):
        row = self.db.execute("SELECT digest,receipt FROM refunds WHERE key=?",
                              (intent["key"],)).fetchone()
        if row and row[0] != intent["digest"]:
            raise ValueError("Provider intent conflict")
        return row[1] if row else None

    def refund(self, intent, lose_ack=False):
        body = intent["body"]
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            prior = self.lookup(intent)
            if prior:
                return prior
            changed = self.db.execute(
                "UPDATE balances SET remaining=remaining-? "
                "WHERE payment=? AND remaining>=?",
                (body["cents"], body["payment"], body["cents"]))
            if changed.rowcount != 1:
                raise ValueError("Insufficient refundable balance")
            receipt = "RF-" + intent["key"][:12]
            self.db.execute("INSERT INTO refunds VALUES (?,?,?)",
                            (intent["key"], intent["digest"], receipt))
        if lose_ack:
            raise TimeoutError("Acknowledgment lost after commit")
        return receipt

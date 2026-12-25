# Listing 9.3 — Simulate acceptance followed by a timeout
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 9, Section 9.7 Lab Implement the Controlled Dispatch Boundary

class FakeProvider:
    def __init__(self):
        self.records = {}
        self.lose_reply_once = True
        self.submissions = 0

    def submit(self, command, payload_hash):
        self.submissions += 1
        key = (command.tenant, command.action_id)
        if key in self.records:
            saved_hash, receipt = self.records[key]
            if saved_hash != payload_hash:
                raise ValueError("Duplicate key payload conflict")
            return receipt
        receipt = f"accepted-{len(self.records) + 1}"
        self.records[key] = (payload_hash, receipt)
        if self.lose_reply_once:
            self.lose_reply_once = False
            raise TimeoutError("Acknowledgement lost")
        return receipt

    def lookup(self, command, payload_hash):
        saved = self.records.get((command.tenant, command.action_id))
        if saved is None or saved[0] != payload_hash:
            return None
        return saved[1]

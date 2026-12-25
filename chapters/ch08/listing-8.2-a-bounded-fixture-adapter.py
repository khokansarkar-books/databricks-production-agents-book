# Listing 8.2 — A bounded fixture adapter
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 8, Section 8.4 Build the Local Fixtures and Tool Boundary

class FixturePorts:
    def __init__(self, data):
        self.data = deepcopy(data)
        self.calls = []

    def read(self, tool, claim_id, session):
        if tool not in {"claim", "inventory", "policy"}:
            raise ValueError("Unknown tool")
        if len(self.calls) >= 3:
            raise RuntimeError("Tool budget exceeded")
        self.calls.append(tool)
        claim = self.data["claim"]
        if (claim_id != claim["claim_id"]
                or claim["region"] not in session.regions):
            raise PermissionError("Unavailable through this path")
        return deepcopy(self.data[tool])

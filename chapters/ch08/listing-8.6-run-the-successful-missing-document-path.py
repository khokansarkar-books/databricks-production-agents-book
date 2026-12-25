# Listing 8.6 — Run the successful missing-document path
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 8, Section 8.6 Assemble the Review Packet

west = Session("specialist-west", ("WEST",))
ports = FixturePorts(FIXTURE)
result = prepare_review(west, "CLM-1001", ports, NOW)
assert result["outcome"] == "NEEDS_INFORMATION"
assert result["missing_documents"] == ["repair_estimate"]
assert result["draft"]["delivery"] == "NOT_SENT"
assert result["draft"]["requires_review"] is True
assert result["citation"]["quote"] == QUOTE
assert ports.calls == ["claim", "policy", "inventory"]

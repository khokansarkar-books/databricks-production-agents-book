# Unnumbered code, Section 4.3
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 4, Section 4.3 Authenticate to the Intended Workspace

databricks auth login \
  --host "https://<your-workspace-url>" \
  --profile book-dev

agentbricks login --profile book-dev

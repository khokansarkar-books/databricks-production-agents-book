# Unnumbered code, Section 4.8
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 4, Section 4.8 Run the Custom Agent and Inspect Its Evidence

uv run python first_agent.py \
  --profile book-dev \
  --endpoint "<tool-capable-model-endpoint>" \
  --experiment "/Shared/<your-development-experiment>" \
  --question "What is missing from claim CLM-1001?"

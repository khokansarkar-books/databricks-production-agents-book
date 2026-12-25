# Listing 16.1 — Define the reviewed configuration
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 16, Section 16.6 Practical Example: Bind Review to a Release

from copy import deepcopy
from hashlib import sha256
import json

def digest(value):
    encoded = json.dumps(value, sort_keys=True,
                         separators=(",", ":"), allow_nan=False)
    return sha256(encoded.encode("utf-8")).hexdigest()


manifest = {
    "release": "claims-r16",
    "target": "prod-west",
    "requester": "builder-1",
    "code": "fixture-commit-16",
    "prompt_version": "claims-prompt/3",
    "model_config": "approved-model-config/7",
    "tool_schema": "claims-tool-schema/2",
    "tool_implementation": "claims-tool/5",
    "permissions": "claims-grants/4",
    "policy": "claims-policy/4",
    "dependency_lock": "claims-dependencies/8",
    "rollback_release": "claims-r15",
}

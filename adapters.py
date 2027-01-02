"""Deterministic, fictional adapters; no model, credentials, APIs or networking."""
from typing import Protocol

class Adapter(Protocol):
    def describe(self) -> dict: ...
    def respond(self, scenario: str) -> dict: ...

class ContractError(ValueError):
    """Invalid or inconsistent synthetic adapter request or response."""

SCENARIOS = frozenset({"greeting", "status"})
RESPONSES = {
    "greeting": "Hello from a fictional adapter.",
    "status": "Synthetic status: ready."
}

class FixtureAdapter:
    def describe(self):
        return {"adapter_id": "demo-fixture", "mode": "synthetic-only", "version": "0.1.0"}
    def respond(self, scenario):
        if scenario not in SCENARIOS:
            raise ContractError("Unknown synthetic scenario")
        return {"scenario": scenario, "text": RESPONSES[scenario], "mode": "synthetic-only"}

class TemplateAdapter:
    def describe(self):
        return {"adapter_id": "demo-template", "mode": "synthetic-only", "version": "0.1.0"}
    def respond(self, scenario):
        if scenario not in SCENARIOS:
            raise ContractError("Unknown synthetic scenario")
        return {"scenario": scenario, "text": f"Fictional template: {scenario}.", "mode": "synthetic-only"}

def invoke(adapter: Adapter, scenario: str):
    if type(scenario) is not str or scenario not in SCENARIOS:
        raise ContractError("Only predefined fictional scenarios are accepted")
    metadata = adapter.describe()
    if (type(metadata) is not dict or set(metadata) != {"adapter_id", "mode", "version"}
            or metadata["mode"] != "synthetic-only" or metadata["version"] != "0.1.0"
            or metadata["adapter_id"] not in {"demo-fixture", "demo-template"}):
        raise ContractError("Invalid adapter metadata")
    response = adapter.respond(scenario)
    expected = RESPONSES[scenario] if metadata["adapter_id"] == "demo-fixture" else f"Fictional template: {scenario}."
    if (type(response) is not dict or set(response) != {"scenario", "text", "mode"}
            or response["mode"] != "synthetic-only" or response["scenario"] != scenario
            or response["text"] != expected):
        raise ContractError("Invalid synthetic response")
    return response

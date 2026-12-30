"""Check fictional Salesforce BA classification expectations and UAT coverage.

This is a local model, not a test of Salesforce configuration or org behavior.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = {"Technical", "Billing", "Other", "Unknown"}
SEVERITIES = {"Critical", "High", "Normal", "Unknown"}


def classify(category, severity):
    if category not in CATEGORIES or severity not in SEVERITIES:
        raise ValueError("Unsupported intake value")
    intake_complete = category != "Unknown" and severity != "Unknown"
    priority = "High" if severity in {"Critical", "High"} else "Medium"
    if severity == "Critical":
        band = "Urgent"
    elif severity != "Unknown" and category in {"Technical", "Billing"}:
        band = category
    else:
        band = "General"
    return {"routing_band": band, "priority": priority,
            "intake_complete": intake_complete}


def check_matrix(matrix):
    reqs = set(matrix["requirements"])
    coverage = set()
    ids = set()
    errors = []
    checks = manual = 0
    for case in matrix["tests"]:
        key = case["id"]
        if key in ids:
            errors.append("Duplicate test ID: " + key)
        ids.add(key)
        linked = set(case["requirements"])
        if not linked or not linked <= reqs:
            errors.append("Invalid requirement link: " + key)
        coverage.update(linked)
        if case["org_status"] != "not-run":
            errors.append("Org evidence not established: " + key)
        if case["kind"] == "model":
            checks += 1
            if classify(**case["inputs"]) != case["expected"]:
                errors.append("Model expectation mismatch: " + key)
        elif case["kind"] == "manual":
            manual += 1
            if not case["action"] or not case["expected"]:
                errors.append("Missing manual UAT details: " + key)
        else:
            errors.append("Unknown test kind: " + key)
    if reqs - coverage:
        errors.append("Uncovered requirements: " + ", ".join(sorted(reqs - coverage)))
    return errors, checks, manual


def main():
    matrix = json.loads((ROOT / "examples/salesforce-uat.json").read_text(encoding="utf-8"))
    errors, checks, manual = check_matrix(matrix)
    if errors:
        print("\n".join(errors))
        return 1
    print(f"Passed: {checks} local classification cases; {manual} manual UAT cases listed.")
    print("All requirements have test coverage; org UAT remains not run.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

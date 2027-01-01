"""Evaluate documented access-lifecycle plans against synthetic fixtures.

This is a tabletop model of a proposed policy, not an IAM enforcement engine.
It never creates, updates or disables accounts, connects to a network service,
revokes sessions or reads real user data. Python 3.9+; no dependencies.
"""
import argparse
from datetime import date
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / "examples/iam-lifecycle-scenarios.json"


def parse_day(value):
    day = date.fromisoformat(value)
    if day.isoformat() != value:
        raise ValueError("Date must be YYYY-MM-DD")
    return day


def string_set(values, field):
    if not isinstance(values, list) or any(type(v) is not str for v in values):
        raise ValueError(f"{field}: expected a list of strings")
    if len(set(values)) != len(values):
        raise ValueError(f"{field}: duplicate entries")
    return set(values)


def validate_policy(policy):
    if policy["version"] != "1.0":
        raise ValueError("Unsupported policy version")
    parse_day(policy["evaluated_on"])
    roles = policy["role_grants"]
    if not isinstance(roles, dict) or not roles:
        raise ValueError("Expected role mapping")
    for role, grants in roles.items():
        string_set(grants, f"role {role}")
    rule = policy["temporary_exception"]
    if (rule["eligible_role"] not in roles or
            type(rule["grant"]) is not str or
            type(rule["approval"]) is not str or
            rule["expires_exclusive"] is not True or
            any(rule["grant"] in grants for grants in roles.values())):
        raise ValueError("Invalid temporary-exception rule")


def propose_plan(policy, case):
    """Return a proposed decision and entitlement delta; never execute it."""
    validate_policy(policy)
    today = parse_day(policy["evaluated_on"])
    effective = parse_day(case["effective_on"])
    existing = string_set(case["existing_grants"], "existing_grants")
    roles = string_set(case["roles"], "roles")
    if case["event"] not in {"joiner", "mover", "leaver", "review"}:
        raise ValueError("Unknown event")
    if type(case["source_verified"]) is not bool or type(case["approved"]) is not bool:
        raise ValueError("Source and approval indicators must be boolean")

    def result(status, desired, reason):
        # null means review/defer without an automated entitlement change.
        if desired is None:
            return {"status": status, "desired_grants": None, "add": [],
                    "remove": [], "session_review_required": False, "reason": reason}
        removed = existing - desired
        return {"status": status, "desired_grants": sorted(desired),
                "add": sorted(desired - existing), "remove": sorted(removed),
                "session_review_required": bool(removed) or status == "disable",
                "reason": reason}

    if not case["source_verified"]:
        return result("verify-source", None, "unverified-event")
    if effective > today:
        return result("defer", None, "not-effective")
    if case["event"] == "leaver":
        # Verified effective departure takes precedence over manager approval.
        return result("disable", set(), "verified-departure")
    if not case["approved"]:
        return result("hold-access", set(), "approval-missing")
    mapping = policy["role_grants"]
    if len(roles) != 1 or not roles.issubset(mapping):
        return result("hold-access", set(), "role-unmapped-or-conflicting")

    role = next(iter(roles))
    desired = set(mapping[role])
    reason = "approved-role"
    exception = case["exception"]
    if exception is not None:
        if not isinstance(exception, dict):
            raise ValueError("Exception must be an object or null")
        rule = policy["temporary_exception"]
        expires = parse_day(exception["expires_on"])
        if (case["event"] == "review" and role == rule["eligible_role"]
                and exception["grant"] == rule["grant"]
                and exception["approval"] == rule["approval"]
                and expires > today):
            desired.add(rule["grant"])
            reason = "approved-exception"
        else:
            reason = "exception-not-eligible"
    return result("apply-plan", desired, reason)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", nargs="?", type=Path, default=DEFAULT)
    args = parser.parse_args()
    try:
        fixture = json.loads(args.fixture.read_text(encoding="utf-8"))
        if not fixture["cases"]:
            raise ValueError("No test scenarios")
        ids = [case["id"] for case in fixture["cases"]]
        string_set(ids, "scenario IDs")
        passed = 0
        for case in fixture["cases"]:
            actual = propose_plan(fixture["policy"], case)
            if actual != case["expected"]:
                print(f"FAIL {case['id']}: expected {case['expected']!r}; found {actual!r}")
            else:
                print(f"PASS {case['id']}: {actual['status']}")
                passed += 1
        count = len(fixture["cases"])
        print(f"{passed}/{count} scenario decisions match.")
        print("No accounts, sessions or network services were accessed.")
        return 0 if passed == count else 1
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print(f"Invalid scenario fixture: {error}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

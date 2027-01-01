"""Validate a structured candidate draft against the fictional permissions API.
No model calls, paid accounts or network access. This checks selected facts only,
not free-text meaning, style, accessibility or approval. Python 3.9+.
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = "/v1/users/{user_id}/permissions"


def expected_facts(spec):
    # The endpoint is selected for this exercise, not discovered by a model.
    operation = spec["paths"][PATH]["get"]
    response = operation["responses"]["429"]
    header = response["headers"]["Retry-After"]
    description = operation["description"]
    # The contract expresses these three requirements as prose. Fail closed
    # if the expected wording changes; a human must review a changed source.
    for fragment in ("permissions:read", "target user's", "Read-only"):
        if fragment not in description:
            raise ValueError(f"Source wording changed; review: {fragment}")
    if "seconds" not in header["description"]:
        raise ValueError("Retry-After unit changed or is unclear; review source")
    return {
        "version": spec["info"]["version"],
        "method": "GET",
        "path": PATH,
        "security_scheme": next(iter(operation["security"][0])),
        "scope": "permissions:read",
        "subject": "target user",
        "read_only": True,
        "rate_limit_status": 429,
        "rate_limit_code": response["content"]["application/json"]["example"]["error"]["code"],
        "retry_header": "Retry-After",
        "retry_unit": "seconds",
        "retry_example": header["example"],
    }


def compare(expected, candidate):
    failures = []
    for key, value in expected.items():
        actual = candidate.get(key)
        # Avoid treating 1 and true (or 60.0 and 60) as interchangeable.
        if type(actual) is not type(value) or actual != value:
            failures.append(f"{key}: expected {value!r}; found {actual!r}")
    unexpected = sorted(set(candidate) - set(expected))
    failures.extend(f"Unrecognized field: {key}" for key in unexpected)
    return failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", nargs="?", type=Path,
                        default=ROOT / "examples/ai-docs-reviewed-facts.json")
    args = parser.parse_args()
    try:
        spec = json.loads((ROOT / "api/openapi.json").read_text(encoding="utf-8"))
        draft = json.loads(args.candidate.read_text(encoding="utf-8"))
        if not isinstance(draft, dict):
            raise ValueError("Candidate must be a JSON object")
        expected = expected_facts(spec)
        failures = compare(expected, draft)
    except (OSError, ValueError, KeyError, TypeError, StopIteration) as error:
        print(f"ERROR: {error}")
        return 1
    if failures:
        for failure in failures:
            print(f"FAIL: {failure}")
        print(f"Review required: {len(failures)} issue(s).")
        return 1
    print(f"PASS: all {len(expected)} selected contract facts match.")
    print("Human editorial and technical review still required.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Check the fictional API reference and example fixtures for consistency.

This is a lightweight content check, not a full OpenAPI validator or live API test.
Run from any directory: python3 scripts/validate_samples.py
"""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
load = lambda path: json.loads((ROOT / path).read_text(encoding="utf-8"))
spec = load("api/openapi.json")
success = load("api/examples/permissions-success.json")
forbidden = load("api/examples/permissions-forbidden.json")
api = spec["paths"]["/v1/users/{user_id}/permissions"]["get"]
assert api["parameters"][0]["required"] is True
assert api["security"] == [{"bearerAuth": []}]
assert list(api["responses"]) == ["200", "400", "401", "403", "404", "429"]
assert api["responses"]["200"]["content"]["application/json"]["example"] == success
assert api["responses"]["403"]["content"]["application/json"]["example"] == forbidden
assert re.fullmatch(r"usr_[0-9]+", success["user_id"])
assert success["role"] == "Support Agent"
expected = {"customer_accounts": ("view", "configured"),
            "billing_invoicing": ("none", "none"),
            "support_tickets": ("edit", "assigned"),
            "reports_analytics": ("view", "own"),
            "admin_console": ("none", "none"),
            "api_integration_access": ("none", "none")}
actual = {p["module"]: (p["level"], p["scope"]) for p in success["permissions"]}
assert len(success["permissions"]) == 6 and actual == expected
assert forbidden["error"]["code"] == "forbidden"
doc = (ROOT / "acme-cloud-permissions-api.md").read_text(encoding="utf-8")
examples = [json.loads(x) for x in re.findall(r"```json\n(.*?)\n```", doc, flags=re.S)]
assert examples == [success, forbidden]
for filename in ["README.md", "acme-cloud-permissions-api.md", "acme-cloud-release-notes.md",
                 "salesforce-case-triage-access.md", "acme-cloud-access-denied-troubleshooting.md",
                 "acme-cloud-user-role-permission-matrix.md", "case-studies.md",
                 "api-quickstart.md", "documentation-architecture.md",
                 "documentation-engineering-lab.md", "salesforce-ba-lab.md",
                 "ai-safety-research-communication.md", "ai-documentation-workflow.md",
                 "technical-writing-ai-evolution.md", "iam-lifecycle-governance.md"]:
    text = (ROOT / filename).read_text(encoding="utf-8")
    for link in re.findall(r"\]\(([^)]+)\)", text):
        if "://" in link or link.startswith("#"):
            continue
        assert (ROOT / link.split("#")[0]).is_file(), (filename, link)
index = load("docs-index.json")
paths = [topic["path"] for topic in index["topics"]]
assert len(paths) == len(set(paths))
for topic in index["topics"]:
    assert all(topic.get(field) for field in ("path", "type", "audience", "version", "scope"))
    assert (ROOT / topic["path"]).is_file()
assert set(paths) == {p.name for p in ROOT.glob("*.md") if p.name not in {"README.md", "index.md"}}
home = (ROOT / "index.md").read_text(encoding="utf-8")
for target in re.findall(r"\{\{ '/([^']+)' \| relative_url \}\}", home):
    target_path = ROOT / target
    if target.endswith(".html"):
        target_path = target_path.with_suffix(".md")
    assert target_path.is_file(), target
print("Passed: example responses, status codes, Support Agent access, document metadata, and relative links.")

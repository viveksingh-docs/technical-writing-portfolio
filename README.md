# Vivek Kumar Singh | Technical writing portfolio

Technical writer with 8+ years of experience across enterprise SaaS and regulated publications, and a Salesforce Certified Administrator. Focus areas: identity and access management (IAM), REST API documentation, Salesforce administration, and structured authoring.

[Professional experience summaries](case-studies.md) cover actual responsibilities in general terms; no employer documentation is reproduced.

[Explore the published portfolio](https://viveksingh-docs.github.io/technical-writing-portfolio/)

## Selected demonstrations

All projects below are fictional, independent learning examples.

| Project | Audience | What it demonstrates |
| --- | --- | --- |
| [Acme Cloud: local API quickstart](api-quickstart.md) | Developers, technical writers | Runnable requests and response verification against a local mock. |
| [Documentation architecture](documentation-architecture.md) | Documentation leads | Structured authoring, docs-as-code and evidence-based review. |
| [Acme Cloud: role and permission matrix](acme-cloud-user-role-permission-matrix.md) | IT administrators, onboarding teams | Role-based access control, a single reference for provisioning, and review controls. |
| [Acme Cloud: troubleshoot access denied](acme-cloud-access-denied-troubleshooting.md) | End users, support teams | Task-based troubleshooting, escalation criteria, and self-service content. |
| [Acme Cloud: inspect user permissions via API](acme-cloud-permissions-api.md) | Developers, IAM administrators | REST API reference, authentication, JSON examples, errors, and OpenAPI contract. |
| [Acme Cloud: release notes for permission inspection](acme-cloud-release-notes.md) | Administrators, integrators | User impact, availability, validation, and change communication. |
| [Salesforce: roll out case-triage access](salesforce-case-triage-access.md) | Salesforce administrators | Least-privilege permission set groups, a pilot rollout, validation, and rollback. |

## Career practice labs

- [Documentation engineering and information architecture](documentation-engineering-lab.md): taxonomy, metadata schema, lifecycle and access design, executable catalog validation, and an inactive CI workflow example.
- [Salesforce business analysis](salesforce-ba-lab.md): stakeholder discovery, process mapping, requirements, Flow blueprint, role access, UAT traceability and a runnable synthetic classification model.

- [AI safety research communication](ai-safety-research-communication.md): an AI-assisted reading exercise based on a public research preprint, with audience-specific explanations, claim-to-evidence traceability and independent writing practice.

- [AI-assisted documentation workflow](ai-documentation-workflow.md): source-backed prompt design, intentionally incorrect structured draft, Python validation against OpenAPI, reviewed sample, and human publication gate.
- [Technical writing in the AI era](technical-writing-ai-evolution.md): researched perspective on role evolution, AI's impact, quality and quantity metrics, skills and growth plan.

- [IAM lifecycle governance case study](iam-lifecycle-governance.md): joiner, mover and leaver decisions, least privilege, administrator procedure, RADIUS triage, original UX copy, read-only API evidence, and a runnable synthetic policy model.

These AI-assisted practice projects use illustrative scenarios and are designed for hands-on learning, reproduction, and independent validation.

## Developer documentation assets

- [OpenAPI 3.1 contract](api/openapi.json)
- [Example success response](api/examples/permissions-success.json)
- [Example forbidden response](api/examples/permissions-forbidden.json)
- [Sample consistency checks](scripts/validate_samples.py) — run `python3 scripts/validate_samples.py` locally.

- [HTTP contract tests](scripts/test_mock_api.py) — run `python3 scripts/test_mock_api.py` locally.
- [Machine-readable topic index](docs-index.json) — identifies audience, content type, version, and scope.

- [Catalog validation](scripts/check_knowledge_catalog.py) — install jsonschema and run the script locally.
- [Salesforce BA model checks](scripts/check_salesforce_uat.py) — run the script locally; actual Salesforce UAT is not run.

- [AI draft fact checker](scripts/check_ai_documentation.py) — run `python3 scripts/check_ai_documentation.py`; compare with the deliberately flawed fixture documented in the workflow lab.

- [IAM lifecycle decision checker](scripts/check_iam_lifecycle.py) — run `python3 scripts/check_iam_lifecycle.py` to exercise 12 synthetic decisions without accessing any account or network service.

## About this work

The Acme Cloud product and its data are fictional, and the Salesforce example is a standalone sandbox design. The AI-assisted demonstrations, mock and tests are provided for review and learning, using synthetic examples without employer source material or customer data.

The writing approach emphasizes task-based content, consistent terminology, explicit assumptions, and verification.


Start with the [API quickstart](api-quickstart.md) to run the mock locally. The mock uses synthetic data and test tokens; it is not a production API.

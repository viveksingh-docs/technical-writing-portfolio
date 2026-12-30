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

## Developer documentation assets

- [OpenAPI 3.1 contract](api/openapi.json)
- [Example success response](api/examples/permissions-success.json)
- [Example forbidden response](api/examples/permissions-forbidden.json)
- [Sample consistency checks](scripts/validate_samples.py) — run `python3 scripts/validate_samples.py` locally.

- [HTTP contract tests](scripts/test_mock_api.py) — run `python3 scripts/test_mock_api.py` locally.
- [Machine-readable topic index](docs-index.json) — identifies audience, content type, version, and scope.

## About this work

The Acme Cloud product and its data are fictional. The Salesforce example is a standalone sandbox design scenario, not a record of a production implementation. The demonstration content, mock and tests were prepared with AI assistance and are intended for review and learning; they do not contain employer source material or customer data.

The writing approach emphasizes task-based content, consistent terminology, explicit assumptions, and verification.


Start with the [API quickstart](api-quickstart.md) to run the mock locally. The mock uses synthetic data and test tokens; it is not a production API.

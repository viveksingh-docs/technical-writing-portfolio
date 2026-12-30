---
layout: portfolio
title: "Documentation architecture: structured content and docs-as-code"
description: "A fictional architecture decision that makes content reuse, versioned contracts and review explicit."
---
# Choose a documentation architecture

**Audience:** Documentation leads and technical writers evolving an enterprise content workflow.

## Scenario

A fictional SaaS team maintains administrator guides, a permission matrix, API documentation, and regulated maintenance information. Engineers change API behavior in Git, while some regulated publications require conditional processing and multiple output formats.

The goal is not to replace a working system simply because a new tool is available. The content's audience, reuse needs, source of truth, and review constraints should determine the approach.

## Decision

| Requirement | Approach | Reason |
| --- | --- | --- |
| API reference | OpenAPI with Markdown guides in Git | API examples can be checked with contract and HTTP tests. |
| Administrator tasks | Task-based Markdown with consistent metadata | Keeps instructions close to product changes and easy to review in a pull request. |
| Regulated, reusable maintenance records | Structured XML topics/modules | Preserves the approved content model, applicability and controlled review. |
| Search and AI-assisted retrieval | Explicit document index with version, scope, and audience | Helps downstream tools locate the right sources without treating an example as a production record. |

## Review workflow

1. An engineer opens a change to an API specification or product requirement.
2. The documentation owner identifies impacted reference topics, examples, release notes, and user procedures.
3. Automated checks compare documented example responses to the contract and run the local mock API tests.
4. AI-assisted drafting may propose edits and flag inconsistencies, but the writer validates the output against source evidence; an engineer or subject-matter expert confirms behavior.
5. Publish only after review. If evidence is missing, remove the claim or explicitly mark it as an assumption.

## Where to see the example

- [Machine-readable document index](docs-index.json): find each topic's content type, audience, version, and scope.
- [API quickstart](api-quickstart.md): verify requests against a local fictional API.
- [Sample validation](scripts/validate_samples.py) and [HTTP tests](scripts/test_mock_api.py): repeatable checks before review.

The repository is a portfolio demonstration, not a production content platform. It does not implement an AI agent, DITA migration, retrieval-augmented generation, or a complete CI/CD pipeline. These are architecture considerations, not assertions of deployed functionality.

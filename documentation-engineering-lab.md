---
layout: portfolio
title: "Documentation engineering lab: versioned, searchable content"
description: "A hands-on synthetic information architecture exercise with metadata, taxonomy, access labels and executable validation."
---
# Documentation engineering lab: versioned, searchable content

**Status:** AI-assisted synthetic practice case. The files and checks are supplied for independent reproduction and review; they are not evidence of a deployed production system.

## Problem and success criteria

A fictional Acme Cloud team has onboarding guides, API references, troubleshooting articles, release notes and administrator procedures. Readers need the right document for their role and product version; editors need to know who owns each topic. A flat list is insufficient for retrieval and maintenance.

The target is a small, machine-readable catalog in which each topic has a stable identifier, audience and category, version, lifecycle state, intended access class, and editorial owner. The repository's public catalog must not contain internal-only topics. An invalid entry must fail a check before publication.

## Information architecture

Use a task-first navigation structure rather than departmental folders:

| Category | Reader question | Topic types |
| --- | --- | --- |
| Get started | How do I get access and begin? | Overview, tutorial |
| Administer | How do I configure or manage access? | Task, reference |
| Integrate | How do I use the API? | Tutorial, reference |
| Troubleshoot | What failed and what should I do? | Troubleshooting |
| Release updates | What changed and who is affected? | Release note |

The [practice catalog](examples/knowledge-catalog.json) contains six synthetic topic records. The [JSON Schema](examples/knowledge-catalog.schema.json) defines allowed fields and values. The existing [document index](docs-index.json) remains a lightweight index of all portfolio samples; the practice catalog demonstrates a stricter content model for selected topics.

### Metadata and access

- A stable ID remains unchanged when a topic is renamed. The source path is a separate field.
- A product version and lifecycle state distinguish current material from archived or draft content.
- An audience is a controlled term, not arbitrary free text. Multiple audiences are allowed.
- An owner is a role, not a personal name or email.
- Access labels describe intended eligibility; labels do **not** enforce access. A public site must exclude restricted content before publication. In a real system, authorization would be enforced independently at storage, search and serving layers.

## Reproduce the checks

Clone this repository and run the following from its root. You need Python 3.9 or later and the jsonschema package for the schema check.

```bash
python3 -m pip install jsonschema
python3 scripts/check_knowledge_catalog.py
python3 scripts/validate_samples.py
python3 scripts/test_mock_api.py
```

The catalog checker validates its structure against the schema, rejects duplicate IDs and paths, verifies source paths and Markdown links, checks the front matter and heading, and refuses restricted topics in the public catalog.

On a new branch, try deliberately changing one entry at a time:

| Experiment | Expected check result |
| --- | --- |
| Set a topic's audience to an unrecognized term. | Schema error. |
| Reuse another topic ID. | Duplicate ID error. |
| Set a topic to internal-only. | Publication guard error. |
| Change a source path to a missing file. | Missing path error. |
| Break a relative link within an indexed Markdown topic. | Broken local link error. |

Restore each change before starting the next experiment. Record the check output in your own learning notes; do not publish a failing catalog.

The [example CI workflow](examples/docs-checks.yml) illustrates how to run these same checks on PRs. It is intentionally an example outside the active workflow directory. A repository owner may copy it to the workflows directory after reviewing its permissions and dependencies.

## Review and retrieval design

When a product change is proposed, search for relevant topics by audience, category and version. A documentation editor confirms scope, a product specialist validates facts, and automated checks flag invalid metadata and relative links. AI may propose a summary or impacted-topic list; a reviewer confirms every change against source evidence.

A production retrieval service would also filter by permissions and version, index only approved content, and preserve provenance. Those components are design considerations, not implemented by this lab.

## Stretch exercise

Add a seventh entry for the [Salesforce triage design](salesforce-ba-lab.md). Choose a justified audience, owner and category, then rerun validation. Explain how you would keep a public learning catalog separate from private operational documentation.

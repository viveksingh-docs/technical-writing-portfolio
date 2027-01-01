---
layout: portfolio
title: "Technical writing in the AI era: from drafting to knowledge ownership"
description: "A research-informed perspective on the changing job, practical AI workflows, quality at scale, and a learning roadmap for technical writers."
---
# Technical writing in the AI era: from drafting to knowledge ownership

**Perspective and learning notes. Updated 1 January 2027.**

> This AI-assisted portfolio essay is a researched exploration of a changing profession. Its recommendations are proposed approaches, not claims that the portfolio owner has deployed these systems. Professional experience and independent practice are kept separate.

A technical writer's task has never been just finding the right words. A developer must know how to make a successful request; an administrator must understand which permissions to grant and which not to grant. If a guide is beautiful but gives the wrong permission or presents an outdated endpoint, it has failed its reader. Generative AI can accelerate the writing process, but it does not remove that responsibility.

This portfolio examines the transition through SaaS documentation, Salesforce administration, identity and access management (IAM), APIs, and structured publications. These disciplines have an important shared principle: information has to remain technically accurate, traceable, and maintainable as systems change.

## How the work is changing

These approaches overlap; the newer one does not make previous practices obsolete.

| Approach | What changes | Skills that carry forward |
| --- | --- | --- |
| Manuals and controlled publications | Release-bound documents for maintenance, operations, and compliance | Precise terminology, safety warnings, reviews, change control |
| Structured authoring | Reusable topics and governed content rather than repeated passages; for example, DITA/XML and S1000D | Information architecture, metadata, single-sourcing |
| Docs-as-code | Markdown and structured sources in version control, with engineering-style review and automated checks | API literacy, Git, continuous integration, editorial judgement |
| AI-assisted documentation | Models propose drafts, summaries, transformations, review findings, and suggested updates | Source selection, prompt/context design, verification, privacy, evaluation |
| AI-ready knowledge systems | Documentation can also serve retrieval and AI-assisted support; the content becomes input to another system | Access-aware retrieval, provenance, content lifecycle, evaluation, governance |

Historical progression is not a universal maturity ladder. A safety-critical manual may still need controlled XML, while a SaaS team may benefit from Markdown with a build pipeline. Choosing the right architecture is itself a valuable skill.

## What the employment evidence does and does not tell us

- The U.S. Bureau of Labor Statistics projects roughly 1% growth for technical writers during 2025–35, compared with roughly 3% across all occupations. It expects around 3,200 openings annually, mostly from workers changing careers or leaving the workforce. BLS names AI-enabled productivity as a factor that may limit growth. This is a **U.S. projection**, not an Indian or worldwide forecast or a guarantee of individual outcomes. [BLS Occupational Outlook Handbook, 2025–35 projection](https://www.bls.gov/ooh/media-and-communication/technical-writers.htm).
- The International Labour Organization's 2025 task-level assessment concludes that transformation is a more likely outcome than wholesale replacement in many occupations exposed to generative AI. Exposure is not the same as observed job loss. [ILO, Generative AI and jobs, 2025 update](https://www.ilo.org/publications/generative-ai-and-jobs-2025-update).
- The World Economic Forum's 2025 survey identifies AI/data skills, cybersecurity, and technology literacy as priorities for growth while analytical thinking and lifelong learning remain important. These are employer expectations across industries, not a technical-writing vacancy count. [WEF, Future of Jobs Report 2025](https://www.weforum.org/publications/the-future-of-jobs-report-2025).

The reasonable conclusion is not that technical writing will disappear, nor that it is immune to disruption. Routine drafting may become less differentiated. This is a reason to build on writing experience, not to abandon the profession. Product knowledge, technical correctness, content ownership, and the ability to design repeatable quality controls are worth developing regardless of what job titles eventually become common.

## What AI can help with, and what stays with the writer

| Documentation task | Useful AI assistance | Writer's responsibility |
| --- | --- | --- |
| Discovery | Suggest open questions and affected topics from a change brief | Establish intended behavior, owner, audience, and version with product/engineering |
| Drafting | Propose a task sequence, table, summary, or first-draft release note | Choose the structure and confirm each fact against the approved sources |
| Reuse | Suggest variants for administrators, developers, and end users | Preserve prerequisites, authorization and scope; avoid inconsistent answers |
| Review | Flag terminology drift, unclear steps, missing error states, or duplicate content | Test the procedure or example and resolve the underlying issue |
| Maintenance | Identify potentially stale topics and draft change summaries | Verify scope, approve changes, maintain links and version histories |

A practical example: suppose an API change adds a quota response. An AI assistant can identify candidate documents and propose an FAQ. But the writer must verify the actual HTTP status, header, units, and retry behavior. In an IAM guide, a model may infer that extending permissions resolves a problem; the writer must reject advice that conflicts with least privilege.

See the companion [AI-assisted documentation workflow lab](ai-documentation-workflow.md) for a deliberately flawed AI-style draft, a corrected troubleshooting note, and executable checks.

## Quantity, quality, and productivity are different measurements

Generating 20 pages faster does not help if each one introduces more rework. Measure the **accepted** output, not the number of generated words.

| Metric | Measurement | Why |
| --- | --- | --- |
| Cycle time | Elapsed time from approved input to accepted publication | Includes review and rework, not just generation |
| Accepted throughput | Approved topics per sprint at comparable complexity | Counts useful quantity, not model output |
| Defect rate | Confirmed factual defects per reviewed topic | Reveals quality degradation |
| Task success | Readers completing a defined task / readers attempting it | Measures whether documentation actually helps |
| Freshness | Changed topics updated by an agreed deadline / impacted topics | Measures maintenance, not new content alone |

Run a small baseline using comparable topics, the same completeness rubric, and similar reviewers. Record both total time and factual defects for a manual workflow and a reviewed AI-assisted workflow. Use synthetic content for a practice run. A faster workflow with more severe defects fails the comparison. Do not generalize from one test or claim productivity percentages without measuring them.

## Design for humans and retrieval

A knowledge assistant can search approved sources and provide them to a language model along with the query, a pattern called retrieval-augmented generation (RAG). It can help an answer reflect the available documentation, but a retrieved passage or citation does not itself guarantee truth. [Microsoft Learn describes RAG and indexes](https://learn.microsoft.com/en-us/azure/foundry/concepts/retrieval-augmented-generation).

For an enterprise documentation team, this creates a responsibility that extends beyond publishing:

- Give each topic a stable ID, audience, owner, effective version and lifecycle state.
- Treat permission filters as enforcement requirements, not just informational metadata. An internal HR procedure must never be exposed to an unauthorized reader through an assistant.
- Test representative questions, incorrect assumptions, unavailable content and access-denied cases. A useful assistant should decline to guess when there is insufficient evidence.
- Keep draft and approved content distinct, and remove superseded content from active retrieval.
- Never send credentials, customer data or confidential employer material to an unapproved model. Use synthetic examples for public learning.

NIST's 2024 [Generative AI Profile (AI 600-1)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) discusses risks such as plausible false outputs, privacy, and information integrity. The controls above are suggested documentation-specific applications, not a claim of certification against the framework.

## Signals from real roles

Three recent employer descriptions illustrate what this blend looks like in practice. Pigment's [Technical Content Engineer](https://jobs.lever.co/pigment/94474b0b-a64a-4816-adb4-73037fcd8b97) combines editorial quality, structured knowledge for readers and agents, content maintenance, and evaluation. Glean's [Content Systems Engineer, Technical Documentation](https://job-boards.greenhouse.io/gleanwork/jobs/4739466005) adds programming, tested automation, and documentation health metrics to connector documentation. Unisys's [Knowledge Management – AI & Content Strategy Engineer](https://unisys.wd5.myworkdayjobs.com/en-US/External/job/Bangalore-KA-India/Knowledge-Management---AI---Content-Strategy-Engineer_REQ576724) emphasizes authoritative content, access governance, metadata, and lifecycle controls. These employer listings were examined in January 2027; they may expire, and they are examples, not proof that the entire occupation is shifting at the same pace.

## A realistic growth plan

| Learning phase | Develop | Produce evidence |
| --- | --- | --- |
| First month | API and Git fundamentals; effective prompts; source traceability | A reviewed OpenAPI reference and an error-recovery article |
| Months 2–3 | Metadata, validation, CI and quality reporting | A repository where a deliberately introduced documentation defect fails a check |
| Months 4–6 | Information architecture, RAG concepts, access controls and evaluation | A synthetic knowledge catalog and an evaluation set including no-answer and restricted-content cases |
| Months 6–12 | Governance, release coordination, analytics and collaboration | A documented pilot proposal or real reviewed project, with measured results only if available |

Progress is not about collecting every tool. A writer can build on domain knowledge and take ownership of one increasingly complex information workflow at a time. Roles worth exploring include documentation engineer, content architect, developer enablement specialist, technical knowledge manager, and AI knowledge governance specialist. Their titles and requirements differ across employers; none guarantees career advancement.

## Reading and practice

- [Google developer documentation style guide](https://developers.google.com/style/) for accessible, consistent writing.
- [GitHub Actions continuous integration](https://docs.github.com/en/actions/get-started/continuous-integration) for automated checks in repository workflows.
- [Documentation engineering lab](documentation-engineering-lab.md) for a synthetic, versioned content catalog.
- [AI-assisted documentation workflow lab](ai-documentation-workflow.md) for hands-on source validation.

*The durable aim is not to compete with AI at producing the most prose. It is to make the information people and systems rely on accurate, useful, and accountable.*

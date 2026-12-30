---
layout: portfolio
title: "Salesforce business analyst lab: service case triage"
description: "Synthetic AS-IS and TO-BE process, stakeholder requirements, permission and data design, Flow blueprint, user stories, tests and traceability."
---
# Salesforce business analyst lab: service case triage

**Status:** AI-assisted synthetic practice case. Requirements, stakeholder roles, records and UAT expectations are fictional. This is a blueprint for a Trailhead Playground or developer org, not a deployed or personally completed Salesforce project.

## 1. Business problem

A fictional service team receives cases with inconsistent issue categories and severity values. A coordinator reads each case and decides which team should handle it. Some cases require reassignment after incorrect categorization; managers cannot easily separate unclassified cases from urgent cases.

**Goal:** Standardize how cases are classified, assign them to the appropriate queue, and produce a dashboard that helps supervisors identify routing exceptions. The targets below are exercise assumptions, not measured performance.

| Measure | Baseline assumption | Target after pilot |
| --- | --- | --- |
| Cases classified on creation | 60% | 95% |
| Cases reassigned because of incorrect routing | 20% | Below 10% |
| Urgent cases incorrectly left in standard triage | 10% | 0% |

Validate definitions, data sources and reporting periods with stakeholders before accepting these targets.

## 2. Stakeholder discovery

| Stakeholder | Decision or discovery question |
| --- | --- |
| Service supervisor | Which issues require urgent handling? Who owns the fallback queue? |
| Service agent | Which fields can be collected at intake without slowing the call? |
| Salesforce administrator | Which entry channels use assignment rules? Are existing Flows or rules competing for ownership? |
| Security owner | Who needs Case access and queue membership? Which fields are restricted? |
| QA lead | What test users, dummy records and rollback checks are available? |

Record agreed decisions in a backlog, and resolve open questions before activating automation.

## 3. AS-IS and TO-BE

**AS-IS:** Receive case → coordinator reviews description → coordinator assigns queue → agent updates case → supervisor manually reviews exceptions.

**TO-BE:** Receive case → capture category and severity → classify using before-save logic → active assignment rule routes new cases → agent accepts and works the case → supervisor monitors unclassified and urgent cases → authorized agent manually resolves exceptions.

The source of truth for classification is the Case record. Classification and queue routing are separate responsibilities.

## 4. Data and access model

| Record or field | Type | Purpose |
| --- | --- | --- |
| Case | Standard object | Service issue and ownership |
| Subject, Description | Standard fields | Intake details; use synthetic content only |
| Priority | Standard field | Mapped from fictional severity values |
| Status, Owner | Standard fields | Lifecycle and queue/user ownership |
| Issue_Category__c | Custom picklist | Technical, Billing, Other, Unknown |
| Severity__c | Custom picklist | Critical, High, Normal, Unknown |
| Routing_Band__c | Custom picklist | Urgent, Technical, Billing, General |
| Intake_Complete__c | Custom checkbox | Both category and severity known |

| Persona | Object/field access design | Record access design |
| --- | --- | --- |
| Service agent | Read/create/edit Case, editable intake fields; read-only routing band | Records owned by agent and authorized queue records |
| Supervisor | Read/edit Case and exceptions; reporting access | Records for supervised team according to approved sharing design |
| Administrator | Configure metadata and automation | Only authorized admin access |

For the practice org, make both custom intake picklists required and default them to Unknown. This allows incomplete intake to be represented without null values; confirm that the actual intake channels also enforce or map missing input to Unknown.

Use a least-privilege permission set design, verify organization-wide defaults, sharing and queue access together, and test with separate users. Field visibility and record access are different controls. Do not give users wider rights just to make a demonstration pass.

## 5. Requirements and acceptance criteria

| ID | User story and acceptance criteria |
| --- | --- |
| BA-01 | As an agent, I want a clear list of categories and severity values. **Given** a case has valid intake values, **when** it is created, **then** the intake-complete flag is true; if either value is Unknown, it is false. |
| BA-02 | As a supervisor, I want critical cases identified first. **Given** severity is Critical, **when** a case is classified, **then** routing band is Urgent, regardless of category. |
| BA-03 | As a routing coordinator, I want non-critical technical and billing cases classified consistently. **Given** severity is known and non-critical, **when** category is Technical or Billing, **then** routing band matches that category; other or unknown inputs use General. |
| BA-04 | As a queue owner, I want new cases routed to the queue that matches routing band. **Given** the active assignment rule runs, **when** a new case is saved, **then** ownership is set to the matching queue with General as fallback. |
| BA-05 | As a security owner, I want agents to edit intake fields but not override routing classification. **Given** an agent lacks routing-field edit access, **when** the agent views a case, **then** routing band is read-only and unrelated records remain inaccessible. |
| BA-06 | As a supervisor, I want a view of incomplete and urgent cases. **Given** authorized cases exist, **when** the report runs, **then** it groups by routing band and can filter incomplete intake. |

## 6. Flow and assignment rule design

Use a before-save record-triggered Flow on Case for new cases and changes to intake fields. Validate the selected trigger conditions in your practice org; ensure a change in category or severity recomputes the fields without creating extra records. Use decision branches in this order:

1. Set Intake Complete to true only when category and severity are known.
2. If Severity is Critical, set Routing Band to Urgent and Priority to High.
3. Else if severity is known and category is Technical or Billing, set the corresponding routing band. Set Priority according to the agreed severity mapping.
4. Otherwise set Routing Band to General. Set Priority based on severity; the exercise mapping is High for Critical or High, Medium otherwise.
5. End. This Flow updates the triggering record only; it does not assign owners.

Configure new-case case assignment rule entries in order: Routing Band = Urgent → Urgent queue; Technical → Technical queue; Billing → Billing queue; otherwise General queue. In a practice org, check that each intake channel actually invokes the assignment rule. Do not activate competing rules or assume the rule reassigns edited cases. BA-04 covers **new** case assignment; ownership of existing cases stays with the authorized handler unless a separate approved process changes it.

Salesforce reference: [Build a record-triggered flow](https://trailhead.salesforce.com/content/learn/modules/record-triggered-flows/build-a-record-triggered-flow) and [Automate case management](https://trailhead.salesforce.com/content/learn/modules/service_lex/service_lex_case_manage).

## 7. Reproduce the blueprint

1. In a temporary Trailhead Playground or developer org, create the fictional Case fields and four queues. Use a blank practice org, not production.
2. Set up the before-save Flow and the assignment rule described above; start with automation inactive.
3. Create separate test personas or verify permission assignments with the administrator. Use synthetic cases only.
4. Run the [UAT test matrix](examples/salesforce-uat.json). Record actual results and any screenshots that contain only dummy values.
5. Create a Cases report grouped by routing band, with an intake-complete filter; verify totals against the test cases.
6. Export a sanitized decision log and update requirement status only after observing evidence. Deactivate the new Flow or restore the previous assignment rule if the test exposes a regression.

The executable model in [scripts/check_salesforce_uat.py](scripts/check_salesforce_uat.py) checks classification expectations and coverage locally. It never connects to Salesforce and cannot establish that the Flow, sharing, queue assignment or report works in an org. Run it using `python3 scripts/check_salesforce_uat.py`.

## 8. Traceability and UAT exit criteria

The test matrix maps BA-01 through BA-06 to classification and manual UAT tests. The local model verifies classification branches. All org-level tests remain **not run**, including assignment rule invocation, field permissions, visibility and reporting. Acceptance requires a test user, expected/actual results, defects resolved or accepted, and owner sign-off.

## Next learning increment

Extend this practice case with a process diagram, a backlog in Jira or GitHub issues, and a sanitized report mock-up. Reconcile the new acceptance criteria and test IDs before changing the design.

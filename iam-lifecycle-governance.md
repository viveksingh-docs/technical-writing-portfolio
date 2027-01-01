---
layout: portfolio
title: "IAM case study: access that follows the employee"
description: "An independent IAM documentation case study covering joiners, movers, leavers, least privilege, RADIUS troubleshooting, UX copy, API evidence, and executable policy scenarios."
---
# Access that follows the employee: an IAM documentation case study

**Independent AI-assisted practice project · January 2027**

I'm interested in the point where identity administration, technical documentation, and access governance meet. A new employee needs relevant access on time. Someone changing teams needs their old permissions removed as well as new ones added. Someone leaving needs a verified offboarding result, not just a closed ticket.

This case study designs a **fictional lifecycle governance pilot** for Acme Cloud, with a separate illustrative office-network access service. It brings together policy decisions, administrator instructions, troubleshooting, interface copy, an existing synthetic API, and a runnable decision model. The scenario, records, and UI messages are original practice material; no employer systems or data are involved.

**Explore:** [Lifecycle policy](#3-policy-and-role-mapping) · [Admin procedure](#4-administrator-task-process-an-access-change) · [RADIUS triage](#5-troubleshoot-office-network-access-radius) · [API evidence](#6-developer-evidence-inspect-application-permissions) · [UX writing](#7-ux-writing-messages-for-decisions-and-progress) · [Runnable scenarios](#8-trace-requirements-to-reproducible-checks)

## 1. The problem and the readers

Imagine a SaaS operations team whose employee role changes are handed off from HR to managers, IAM administrators, and application owners. The current process documents access grants separately from deprovisioning. An employee who moves from Support to Billing might retain the ability to edit tickets, even when their new role does not require it.

The primary goal of the proposed pilot is to make each lifecycle change explainable: **who needs which access, who approves it, which access must be removed, and what evidence proves the work is complete.**

| Reader | Information needed |
| --- | --- |
| Employee and manager | Which access is available, why a request is pending, and how to resolve it |
| IAM administrator | Prerequisites, target access, additions and removals, exceptions, and escalation |
| Support analyst | How to distinguish authentication, authorization, and service faults |
| Integration developer | A contract-backed way to inspect Acme application permissions |
| Security or audit reviewer | Source event, decision, approval, actual result, and traceable evidence |

The deliverables on this page form one documentation set: a lifecycle concept and policy, a task guide, a troubleshooting decision table, original UX copy, an API evidence example, and a test-to-requirement mapping.

## 2. Understand the architecture

Authentication establishes who is signing in; authorization determines what the authenticated identity can do. Single sign-on (SSO) allows a supported application to rely on an authentication relationship with an identity provider, and multifactor authentication (MFA) strengthens authentication with distinct factors. Neither by itself assigns all required application permissions.

Provisioning creates or maintains accounts and access assignments; **role-based access control (RBAC)** maps defined roles to entitlements. A separate interface, such as SCIM, can support exchanging user and group identity data across supported systems. The pilot does not implement SCIM or SSO; they identify integration concerns for a future design review. [RFC 7644](https://www.rfc-editor.org/rfc/rfc7644.html) defines the SCIM protocol for identity provisioning.

```text
Approved HR event (join / move / leave)
                 |
                 v
Identity source verification + effective date
                 |
                 v
Role mapping + approval / exception review
                 |
                 v
Proposed access plan (add / remove / hold)
                 |
       Administrator review
                 |
                 v
Approved enforcement services and evidence
      |                    |
      v                    v
App access checks     Network access checks
      |                    |
      +---------+----------+
                v
Reconcile observed access + close or escalate
```

The decision-plan model, the application's read-only permissions API, and office-network sign-in are separate concerns. A successful network sign-in does not prove that Acme application permissions are correct. A successful application permissions inspection does not prove that network access, active sessions, or other services have been revoked.

## 3. Policy and role mapping

For this small pilot, define one baseline role at a time. The two business roles below are a scoped subset of the larger [fictional Acme permission matrix](acme-cloud-user-role-permission-matrix.md). The compact entitlement strings are local planning identifiers, not API field values or an actual product's permission names.

| Planned capability | Support Agent | Billing Specialist |
| --- | --- | --- |
| Customer accounts | Read | Read |
| Billing and invoices | None | Edit |
| Support tickets | Edit assigned tickets | Read |
| Reports | Read own reports | Read within configured policy |
| Admin console | None | None |
| API integration access | None | None |

The [synthetic policy and decision scenarios](examples/iam-lifecycle-scenarios.json) express these baseline sets. Billing's read scope in this example is governed separately; no blanket record access is inferred. The sole temporary exception supported by the pilot is team-report read access for a Support Agent, subject to designated security approval and an expiry date. That sample exception is explicitly in addition to the baseline, not a new baseline entitlement.

Design decisions:

- **Default deny:** an unknown role or a conflicting combination does not create additional access. Resolve the role mapping before enabling access in the proposed pilot.
- **Replacement rather than accumulation:** a verified, effective mover event proposes the new approved set and identifies old grants that must be removed.
- **Traceable exceptions:** a time-limited exception requires the configured security approval and becomes ineligible at the start of its expiry date in this day-level simulation. A production policy would define time zones, timestamps, approval evidence, and enforcement.
- **Departure priority:** a verified, effective leaver event proposes disabling the identity, removing all tracked grants, and reviewing session revocation. A separate manager approval is not required to begin approved offboarding in this fictional policy.
- **No blind changes:** if an event's source is unverified, the plan proposes no automated action and routes it for investigation. A reported departure with an unverified source warrants prompt escalation and authorized verification.

The design draws on NIST SP 800-53 Rev. 5, controls AC-2 (account management), AC-6 (least privilege), and the [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) for default-deny and request-level access checks. This is a learning design, not a compliance certification.

### Lifecycle decision table

| Event | Conditions | Proposed action | Administrator verifies |
| --- | --- | --- | --- |
| Joiner | Verified source, effective date, one approved role | Grant baseline; otherwise hold pending review | Correct role and allowed/denied actions |
| Mover | Verified effective transfer, new mapping approved | Replace the role grants and flag removed access for session review | Old access no longer works; new required access works |
| Mover missing approval or mapping | Verified effective transfer, incomplete approval or conflicting/unknown role | Hold access pending expedited review | Source confirmed, appropriate temporary hold applied through authorized process |
| Leaver | Verified effective departure | Disable access, remove tracked grants, request session revocation | Disablement, access removal and session state confirmed across each in-scope service |
| Review | Source and baseline approved; temporary exception expires or is ineligible | Keep baseline, remove ineligible exception | Exception no longer authorizes its extra action |
| Any event | Future effective date or unverified source | Defer until effective or escalate source verification; no automatic change | Source, timing, and owner confirmed |

A hold/disable decision is a proposed state, not a completed system action. Follow the organization's authorized change policy, especially before a hold interrupts service.

## 4. Administrator task: process an access change

**Audience:** IAM administrators. **Prerequisites:** authorization to manage the in-scope identities, an approved access policy, a verified source event, and the relevant service owners. Use the approved administrative tools for the actual environment. The following flow is a proposed procedure, not instructions for a live Acme admin screen.

**Example:** A synthetic Support Agent transfers to Billing effective 1 January 2027.

1. Match the verified HR event to the identity record. Use the approved identifier and check the effective date. If the source is uncertain, escalate it rather than applying changes.
2. Review current application and network entitlements, including temporary exceptions, using authorized read-only views.
3. Confirm the new approved role and business need with the responsible manager. If the mapping conflicts or authorization is missing, follow the approved hold and escalation process.
4. Compare current grants with the new desired set. In this example, keep customer account read access and remove assigned-ticket edit and own-report read grants. Add the appropriate Billing baseline grants. Do not retain the old role just for convenience.
5. Review the approved change plan. Apply only authorized changes through the appropriate enforcement services. If there is a dependency or partial failure, mark the work pending and alert the service owner; do not claim completion.
6. Verify both a permitted action and a denied action in a suitable test environment. Confirm that sessions or other service state cannot continue using removed privileges. Record the observed result, source event, policy version, approver, and evidence reference.
7. Close the change only after required confirmations arrive. If access removal remains unverified, keep the case open and escalate under the agreed priority.

**Offboarding variation:** For a verified departure, inventory in-scope application and network access, remove the grants, initiate session/token revocation through approved procedures, and check each service's result. Account disablement alone does not prove active sessions have ended. Preserve required records in accordance with the applicable retention policy, rather than deleting audit evidence.

**Rollback:** For a mistaken grant, remove only the unauthorized addition and record the correction. Restoring previous access after a transfer or departure requires a newly verified authorized event; never treat rollback as permission to reinstate access automatically.

## 5. Troubleshoot office-network access (RADIUS)

This illustrative network-access service is separate from the Acme API. RADIUS is a protocol that communicates access requests and decisions between a network access server (NAS) and RADIUS server. A NAS is a network device or gateway that requests access on behalf of a connecting user. RADIUS replies described in [RFC 2865, sections 4.2–4.4](https://www.rfc-editor.org/rfc/rfc2865.html) are not application HTTP status codes.

The following is a decision guide for authorized support personnel examining approved logs, not a setup or authentication test procedure. No RADIUS server, device, or real connection is provided by this portfolio.

| Observed outcome | Interpretation | Safe next action |
| --- | --- | --- |
| Access-Accept | The RADIUS server accepted the requested access, subject to its response attributes | Check the network service's recorded session and approved policy if the user still cannot connect; do not assume application access is granted |
| Access-Reject | The request was denied; the reply alone does not establish the cause | Check verified identity state, approved network entitlement, and authorized server-side reason; route an unresolved denial to the responsible owner |
| Access-Challenge | Authentication needs a further supported exchange | Follow the approved client authentication flow; do not request passwords, secrets, or verification codes through a support ticket |
| No response / timeout | No usable reply was observed; this is not an Access-Reject packet | Ask the network owner to inspect approved service-health and connectivity records, transport and peer-validation logs, and the time of the event |
| Encrypted-transport validation failure | The transport could not establish its expected trusted peer | Escalate to the network/security owner for approved certificate or trust remediation. Do not disable verification or fall back to an insecure transport |

For secure deployment, refer to the organization's supported and reviewed RADIUS transport profile. [RFC 6614](https://www.rfc-editor.org/rfc/rfc6614.html) describes RADIUS over TLS; [RFC 9765](https://www.rfc-editor.org/rfc/rfc9765.html) describes an experimental RADIUS/1.1 profile that removes legacy MD5 mechanisms when negotiated. These specifications are technical background for reviewers, not claims of an implemented transport in the pilot.

**Synthetic support handoff:** case NET-1042 · 1 January 2027 09:15 UTC · office network · observed Access-Reject · lifecycle change M01 · source and application role verified; network authorization outcome requires the network owner. Include the sanitized correlation reference and timestamp, but never passwords, shared secrets, authentication tokens, or personal log contents in a public document.

## 6. Developer evidence: inspect application permissions

Use the existing [Acme Cloud OpenAPI 1.3.0 contract](api/openapi.json) and [API reference](acme-cloud-permissions-api.md) to inspect a target user's existing permissions. This endpoint is **read-only**. It is not an account creation, role-change, SCIM, session-revocation, or network access endpoint.

The mock contains a single fictional user (usr_1042) with the Support Agent role. It illustrates the pre-transfer snapshot, not the mover's final state. To reproduce this snapshot and its errors, run the existing [local API quickstart](api-quickstart.md), which uses demo tokens only on a loopback service.

| Contract item | Verified value | Interpretation |
| --- | --- | --- |
| Operation | `GET /v1/users/{user_id}/permissions` | Inspect target user |
| Authorization | IT Administrator; `permissions:read`; bearer token | Caller must be authorized to inspect |
| 200 | User role and six module permissions | Compare effective access to the approved policy |
| 400 | invalid_user_id | Check the synthetic identifier format |
| 401 | unauthenticated | Obtain valid authentication through the approved flow |
| 403 | forbidden | Check authorization; do not grant wider access to bypass denial |
| 404 | user_not_found | Confirm identifier and environment through authorized support |
| 429 | rate_limited | Honor Retry-After in seconds; contract example value is 60 |

After starting the loopback mock as described in the quickstart, inspect the synthetic snapshot:

```bash
curl -i http://127.0.0.1:8000/v1/users/usr_1042/permissions \
  -H 'Authorization: Bearer demo-admin'
```

Expected: `200 OK`. Replacing the demo token with `demo-support` intentionally simulates `403 Forbidden`. These are fixed demo outcomes; the mock does not implement OAuth or an access-control engine.

The successful example contains `support_tickets` at `edit`/`assigned`, and `admin_console` at `none`/`none`. The forbidden example returns the error code `forbidden`, with a synthetic `request_id`. See the [success fixture](api/examples/permissions-success.json) and [forbidden fixture](api/examples/permissions-forbidden.json). A 200 response provides application access evidence only for the point in time represented by the response; it does not confirm lifecycle execution.

## 7. UX writing: messages for decisions and progress

A precise message describes what the user can do next without disclosing sensitive information or implying a change has already happened. The following are original proposed messages for the fictional pilot. They are not copied from an existing product interface.

| Surface | Proposed text | Editorial reason |
| --- | --- | --- |
| Admin confirmation dialog | **Review access changes**. This plan removes previous-role permissions and adds the approved new-role permissions. Review the details before approving. Buttons: Review changes / Approve plan | Approval describes a proposed plan; separates adding from removing |
| Pending access request | **Waiting for approval**. The request is saved. Access will be updated after the required review and verification. | States progress without promising a timing or result |
| Unresolved role mapping | **Role mapping needs review**. No new access has been granted. Ask the access administrator to confirm the approved role. | Explains action without encouraging excessive privileges |
| Offboarding progress | **Revocation pending**. An administrator must confirm access removal and session revocation before this case can be closed. | Distinguishes a request from observed revocation |
| Generic unauthenticated sign-in error | **Unable to sign in**. Check your approved sign-in process. If the issue continues, contact IT Support. | Gives recovery direction without revealing whether an account exists |

These are sample content designs. Final wording should be checked for accessibility, actual UI state, translations, and support ownership. Interface copy never substitutes for backend authorization.

## 8. Trace requirements to reproducible checks

The model is a documentation-quality and decision-consistency exercise. It reads a fictional policy and scenarios, proposes a desired state and entitlement delta, and checks the result against independently stated expected outcomes. It never enforces permissions, accesses an identity, changes an account, or sends a network request.

| Requirement | Responsible role | Expected evidence | Fixture / method |
| --- | --- | --- | --- |
| R01: approved, effective, mapped join | IAM administrator / manager | Only approved baseline grants are proposed | J01, J02, J03, U01 |
| R02: replace rather than stack grants | IAM administrator | Correct additions/removals; removed grants flag session review | M01, M02, M03 |
| R03: verified departure, full tracked revocation plan | HR / IAM administrator / service owners | Empty desired grant set; disable and session-review flag | L01, L02 |
| R04: bounded temporary access | Security reviewer | Only approved eligible temporary grants; exclusive expiry | E01, E02, E03 |
| R05: authorized app inspection | Integration developer | Positive/negative HTTP responses match the synthetic contract | Existing local API tests; no live endpoint |
| R06: network troubleshooting | Network support | Correct decision interpretation and safe escalation | Tabletop review of the RADIUS guide; no server or network test |
| R07: no premature completion claim | Content reviewer | UI messages match verified change state | Manual content review; not UI usability testing |

Run the 12 synthetic lifecycle scenarios using Python 3.9+ from the repository root:

```bash
python3 scripts/check_iam_lifecycle.py
python3 scripts/validate_samples.py
python3 scripts/check_ai_documentation.py
```

The supplied fixtures return **12/12 scenario decisions matched** in a local code check. A deliberately incorrect M01 removal expectation fails; invalid date formats, non-boolean approval/source flags, and duplicate scenario IDs are rejected. These are model results, separate from testing a deployed IAM system. For your own negative check, make a copy of the fixture, change M01's expected removal set to an incorrect value, and run the same checker with your copied fixture path. It should report a mismatch and exit with a nonzero code. Review the [model source](scripts/check_iam_lifecycle.py) and [scenarios](examples/iam-lifecycle-scenarios.json) before changing the policy.

A matching result checks the proposed plan logic, not the behavior of a real authorization system or the correctness of all possible identity states. Production enforcement, interoperability, concurrent changes, revocation timing, and security testing require separate engineering and security assessment.

## 9. Documentation ownership, AI assistance, and measurement

Keep the policy file, case fixtures, administrator guide, network decision table and API examples under version control. The [example CI workflow](examples/docs-checks.yml) includes the lifecycle checker; it is an inactive example for review, not an enabled production control. If a role changes, review affected task steps, training, UI messages, policy expectations and relevant API evidence together.

- **Source owner:** HR/identity process owner verifies the event and role taxonomy.
- **Technical reviewers:** IAM, application, and network owners verify behavior in their respective services.
- **Documentation owner:** maintains the audience, terminology, tested examples, source links, related pages, change history, and release coordination.
- **Publication review:** compare the approved policy version with test fixtures, confirm all unauthorized actions remain denied, review error guidance and copy, and remove confidential or expired data.

Use approved AI assistance to propose a change-impact checklist, flag phrases that confuse authentication and authorization, or compare a draft's structured facts with a versioned source. Keep synthetic/public data in the lab; AI output requires human technical review. For a reusable prompt-and-validation exercise, see the [AI documentation workflow](ai-documentation-workflow.md).

Measure the real outcomes only after a controlled pilot. Candidate metrics: onboarding cycle time from approved event to verified access; correctly removed old entitlements divided by sampled entitlements requiring removal; offboarding cases with complete revocation evidence divided by departures; and support tickets caused by missing or incorrect access. Establish a baseline and owner for each; no productivity, incident reduction, or rollout success is measured in this exercise.

## 10. Takeaways and references

A useful IAM documentation set makes the access decision and its verification separable. In this practice project, defensive role mapping, a reproducible decision model, plain-language procedures, API evidence, support triage, and UX status messages all follow that principle. It is the same documentation mindset I want to carry into larger identity and knowledge-governance projects.

- [NIST SP 800-53 Rev. 5, Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/final), AC-2 and AC-6.
- [NIST SP 800-63B-4, Authentication and Authenticator Management](https://csrc.nist.gov/pubs/sp/800/63/b/4/final).
- [IETF RFC 7644, SCIM protocol](https://www.rfc-editor.org/rfc/rfc7644.html).
- [IETF RFC 2865, RADIUS](https://www.rfc-editor.org/rfc/rfc2865.html); [RFC 6614, RADIUS over TLS](https://www.rfc-editor.org/rfc/rfc6614.html); [RFC 9765, RADIUS/1.1](https://www.rfc-editor.org/rfc/rfc9765.html).
- [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html).

The transferable skills in this project are policy interpretation, task-based and reference writing, RBAC governance, API literacy, error recovery, UI copy, documentation testing, evidence traceability, collaboration planning, and AI-assisted editorial review.

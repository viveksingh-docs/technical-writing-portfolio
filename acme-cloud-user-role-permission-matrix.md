---
layout: portfolio
title: "Acme Cloud: role and permission matrix"
---
# User role and permission matrix

*Sample documentation — portfolio piece. Company, product, and data below are fictional; created to demonstrate documentation approach and structure only.*

## Purpose

This document defines the system access each role receives within the Acme Cloud Platform. It exists so that:

- New hires receive the correct access on day one, without manual guesswork.
- IT and Access Administration can provision and audit access consistently.
- Engineering and Product can build automated provisioning around a single source of truth.

This matrix is the reference document behind Acme Cloud's automated onboarding workflow. When a new hire's job title is set in the HR system, the onboarding automation reads this matrix to assign the correct role, permissions, and module access automatically — removing the need for manual profile creation.

## Scope

This matrix covers the following Acme Cloud modules:

- **Customer Accounts** — customer records, contact details, account history
- **Billing & Invoicing** — invoices, payment records, subscription management
- **Support Tickets** — customer support case management
- **Reports & Analytics** — dashboards and reporting tools
- **Admin Console** — user, role, and system configuration management
- **API / Integration Access** — programmatic access to Acme Cloud data

## Access Levels

| Level | Definition |
|---|---|
| None | No access to the module |
| View | Can view records but not modify them |
| Edit | Can view and modify records within defined scope |
| Admin | Full access, including configuration and irreversible actions |

## Role & Permission Matrix

| Role | Customer Accounts | Billing & Invoicing | Support Tickets | Reports & Analytics | Admin Console | API / Integration Access |
|---|---|---|---|---|---|---|
| Sales Representative | Edit (own accounts) | View | None | View (own) | None | None |
| Sales Manager | Edit (team accounts) | View | View | Edit (team) | None | None |
| Support Agent | View | None | Edit (assigned tickets) | View (own) | None | None |
| Support Manager | View | None | Edit (all tickets) | Edit (team) | None | None |
| Billing Specialist | View | Edit | View | View | None | None |
| Implementation Engineer | Edit | View | Edit | View | View | Edit |
| IT Administrator | Edit | Edit | Edit | Edit | Admin | Edit |
| Executive | View | View | View | Edit (all) | None | None |

## How This Document Is Used

1. **Onboarding automation.** When HR creates a new hire record, the automation workflow reads the new hire's job title, matches it to a role in this matrix, and provisions the corresponding access automatically. Manual provisioning is now the exception, reserved for roles not yet mapped here.
2. **Access audits.** IT Administration reviews this matrix quarterly against actual system permissions to confirm no drift has occurred.
3. **New role requests.** When a new job title is created, the requesting manager and IT Administration add a row to this matrix before any account is provisioned — access is never granted ad hoc.

## Related documentation

- [Troubleshoot access denied](acme-cloud-access-denied-troubleshooting.md)
- [Inspect user permissions via API](acme-cloud-permissions-api.md)

## Change History

| Version | Date | Change | Author |
|---|---|---|---|
| 1.0 | — | Initial matrix published | Technical Documentation |
| 1.1 | — | Added Implementation Engineer role following platform expansion | Technical Documentation |
| 1.2 | — | Clarified Support Manager ticket-editing scope after audit finding | Technical Documentation |

---

*Written using plain-language, controlled-vocabulary principles — consistent terminology, one term per concept, active voice — to keep the matrix unambiguous for both human readers and the automation that consumes it.*

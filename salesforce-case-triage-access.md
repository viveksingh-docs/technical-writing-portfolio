---
layout: portfolio
title: "Salesforce: roll out case-triage access"
---
# Roll out case-triage access with Salesforce permission set groups

> **Sandbox design example:** This scenario uses fictional roles and records. Salesforce product steps are based on the official documentation linked below. No live Salesforce org has been configured or tested by this sample.

## Scenario

A new customer support team needs to triage cases in Salesforce Lightning Experience. Agents should read customer accounts, work on cases they are allowed to access, and view case-related fields needed for triage. They should not delete cases or bypass record-sharing controls.

Use a dedicated permission set group rather than creating a new profile for every job title. This guide covers a small pilot, access verification, and rollback.

**Audience:** Salesforce administrators and access reviewers.

## Before you begin

- Obtain approval from the case process owner and security reviewer.
- Use a sandbox with a representative pilot user and case records. Confirm the user license supports the Case and Account objects.
- Review existing access, including profile permissions, direct permission sets, permission set groups, role hierarchy, and sharing. Permission sets are additive; leaving a permission unchecked doesn't remove permissions granted elsewhere.
- Confirm you are authorized to manage and assign permission sets in the org.

## 1. Plan the access

Create two reusable permission sets and combine them in one group.

| Proposed permission set | Object | Required access | Explicit exclusions |
| --- | --- | --- | --- |
| Case Triage | Case | Read, Edit | No Create, Delete, View All Records, or Modify All Records for this assignment. |
| Customer Context | Account | Read | No Create, Edit, Delete, View All Records, or Modify All Records for this assignment. |

Proposed group: `Support Case Triage Pilot`.

Field-level security remains a separate decision. Give agents access only to approved fields; for example, Case Subject, Status, and Priority, with edit permission only where required. Review sensitive fields against the organization's data-governance requirements.

## 2. Create the permission sets

1. In Salesforce, open **Setup**.
2. In **Quick Find**, enter `Permission Sets`, and select **Permission Sets**.
3. Select **New**. Enter a label and applicable license configuration, then save.
4. In the permission set, open **Object Settings**, select the relevant object, and edit its permissions.
5. Configure the approved object and field permissions from the access plan, then save.
6. Repeat for the second permission set.

## 3. Create and assign the permission set group

1. In **Setup**, search for and open **Permission Set Groups**.
2. Create a group named `Support Case Triage Pilot`.
3. Open the group, add the two permission sets, and confirm its recalculation status is successful before assigning it.
4. Open **Manage Assignments**, select **Add Assignments**, and choose the pilot user.
5. Review the assignment and complete it. Apply an expiration date if the pilot has a defined end date.

## 4. Validate access

Test these outcomes with the pilot account in the sandbox. An administrator should confirm the effective access and the source of any unexpected permission.

| Test | Expected result | Evidence |
| --- | --- | --- |
| Open a case the user is allowed to access | Case details are visible. | Test case ID and access result |
| Update an approved field on an accessible case | Change saves. | Field and test result |
| Attempt to open a case outside the user's sharing scope | Access is rejected unless another authorized sharing mechanism grants access. | Test result and sharing review |
| Attempt to delete a case | Action is not available unless another assignment grants delete. | Effective access review |
| Open an accessible customer account | Approved account fields are visible; no edit granted by this group. | Test result |
| Inspect an unapproved sensitive field | Field isn't visible unless granted through a different permission source. | Field-access review |

The permission set group controls object and field permissions, not all record visibility. Review record-sharing rules separately. If any negative test fails, identify the source of the broader grant; do not treat the pilot as passed.

## 5. Roll back or expand

If a test fails, remove the group assignment from the pilot user through **Manage Assignments** and check that pilot access is removed. Review other assignments before deciding whether to change them. Document the failure and repeat the pilot only after approval.

If the pilot passes, obtain the process owner's sign-off, record the assigned users and validation results, then expand to the approved user group. Keep an access review schedule and reassess assignments when job functions change.

## Official Salesforce references

- [Create permission sets](https://help.salesforce.com/s/articleView?id=platform.perm_sets_create.htm&language=en_US&type=5)
- [Create a permission set group](https://help.salesforce.com/s/articleView?id=perm_set_groups_create.htm&language=en_US&type=5)
- [Assign permission set groups to users](https://help.salesforce.com/s/articleView?id=perm_set_groups_assign.htm&language=en_US&type=5)
- [Trailhead: manage object access](https://trailhead.salesforce.com/content/learn/modules/data_security/data_security_objects)

See also the fictional [Acme Cloud permission matrix](acme-cloud-user-role-permission-matrix.md) for a product-agnostic access-reference example.

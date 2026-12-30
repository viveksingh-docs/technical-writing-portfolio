---
layout: portfolio
title: "Acme Cloud: permission inspection release notes"
---
# Acme Cloud 1.3: permission inspection API

> **Fictional release note.** This sample demonstrates how to communicate an API change to administrators and integration developers.

## New feature

Administrators can inspect a user's module-level access through the read-only permissions API. The response includes the assigned role, access levels, and record scopes.

Previously, the [role and permission matrix](acme-cloud-user-role-permission-matrix.md) was the reference for expected access. The API provides a structured representation of the target user's access for comparison with that reference.

## Who is affected?

- **IT Administrators:** Inspect users' permissions during onboarding and access reviews.
- **Integration developers:** Use an authorized request to retrieve permissions as JSON for an audit workflow.
- **End users:** No change to existing roles, permissions, or sign-in behavior.

## Before you use the API

An IT Administrator must have API access and an OAuth token with the `permissions:read` scope. The API is read-only; it cannot grant or revoke access.

## Compatibility

This is a new endpoint in the fictional v1 API. Existing endpoints and role definitions are unchanged. Clients should not assume that additional response fields are impossible; parse fields needed by the integration.

## Documentation

- [Permissions API reference](acme-cloud-permissions-api.md)
- [OpenAPI contract](api/openapi.json)
- [Role and permission matrix](acme-cloud-user-role-permission-matrix.md)

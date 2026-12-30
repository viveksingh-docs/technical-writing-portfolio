---
layout: portfolio
title: "Acme Cloud: inspect user permissions via API"
---
# Inspect a user's permissions via API

> **Portfolio demonstration:** Acme Cloud is a fictional SaaS product. This is a fictional API contract with a runnable local mock, not a production service. All identifiers and example responses are synthetic.

## Overview

Use the permissions API to compare a user's effective module access with the [role and permission matrix](acme-cloud-user-role-permission-matrix.md) when validating onboarding or investigating an access issue.

The endpoint returns access levels and record scope; it doesn't return customer records or modify permissions.

**Audience:** IAM administrators and integration developers.

## Prerequisites

- An authorized IT Administrator account with API access.
- An OAuth bearer token with the fictional `permissions:read` scope.
- The target user's Acme Cloud identifier (for example, `usr_1042`).

Tokens must be managed securely. Never commit a token or use an actual employee identifier in an example.

## Endpoint

```http
GET /v1/users/{user_id}/permissions
```

Base URL: `https://api.acme-cloud.example` (illustrative only). To make a real local request using synthetic data, follow the [API quickstart](api-quickstart.md).

| Parameter | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `user_id` | Path | String | Yes | Unique user identifier, such as `usr_1042`. |
| `Authorization` | Header | String | Yes | `Bearer <access_token>`. |
| `Accept` | Header | String | No | Specify `application/json` for JSON responses. |

## Example request

```bash
curl --request GET \
  --url 'https://api.acme-cloud.example/v1/users/usr_1042/permissions' \
  --header "Authorization: Bearer ${ACME_ACCESS_TOKEN}" \
  --header 'Accept: application/json'
```

The administrator's token authorizes the request; the response describes the **target user**, not the administrator.

## Successful response

`200 OK`

```json
{
  "user_id": "usr_1042",
  "role": "Support Agent",
  "permissions": [
    {"module": "customer_accounts", "level": "view", "scope": "configured"},
    {"module": "billing_invoicing", "level": "none", "scope": "none"},
    {"module": "support_tickets", "level": "edit", "scope": "assigned"},
    {"module": "reports_analytics", "level": "view", "scope": "own"},
    {"module": "admin_console", "level": "none", "scope": "none"},
    {"module": "api_integration_access", "level": "none", "scope": "none"}
  ]
}
```

| Field | Description |
| --- | --- |
| `user_id` | The requested user identifier. |
| `role` | The assigned job role. |
| `permissions[].module` | The module identifier. |
| `permissions[].level` | `none`, `view`, `edit`, or `admin`. |
| `permissions[].scope` | `none` (no access), `own`, `team`, `assigned`, `all`, or `configured` (the record scope defined by platform policy). |

## Errors and recovery

| HTTP status | Error code | When it occurs | What to do |
| --- | --- | --- | --- |
| 400 | `invalid_user_id` | The user ID has invalid syntax. | Check the ID format and correct the request. |
| 401 | `unauthenticated` | The bearer token is missing, invalid, or expired. | Obtain a valid token and resend. |
| 403 | `forbidden` | The caller lacks administrator authorization or scope. | Verify the token scope and approved role. Do not grant broader access solely to retry. |
| 404 | `user_not_found` | The authorized caller requested an unknown user. | Verify the user ID and environment. |
| 429 | `rate_limited` | Request quota exceeded. | Honor the `Retry-After` response header. |

Example `403 Forbidden` response:

```json
{
  "error": {
    "code": "forbidden",
    "message": "Your account is not authorized to inspect user permissions.",
    "request_id": "req_01742"
  }
}
```

## Validate the result

1. Match the returned role to the approved [permission matrix](acme-cloud-user-role-permission-matrix.md).
2. Check module access and scope independently. An edit privilege for assigned tickets must not permit editing unassigned tickets.
3. Record the request ID if the endpoint returns an error. If access differs from the approved matrix, raise an access issue rather than widening permissions.
4. Confirm that the user can complete an approved task and cannot perform a prohibited action in a test environment.

## Contract and examples

- [OpenAPI 3.1 specification](api/openapi.json)
- [Success example](api/examples/permissions-success.json)
- [Forbidden example](api/examples/permissions-forbidden.json)
- [Release notes](acme-cloud-release-notes.md)

The contract and fixtures in this repository are consistent with this reference. No remote endpoint is contacted by the sample validation script. The [HTTP test suite](scripts/test_mock_api.py) checks the local mock separately.

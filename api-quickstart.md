---
layout: portfolio
title: "Quickstart: inspect permissions with a local API"
description: "Run the fictional Acme Cloud API locally and compare documented success and error responses."
---
# Inspect user permissions with a local API

**Audience:** Integration developers and technical writers validating examples.

In this exercise, run a small local mock API, inspect a user's permissions, reproduce an authorization error, and validate the documented responses.

> Acme Cloud is fictional. The mock uses synthetic data and known test tokens; it does not implement OAuth, production security, or rate limiting. Never use these tokens or expose this mock as a real service.

## 1. Start the mock server

You need Python 3.9 or later, Git, and curl (or an equivalent HTTP client). Open a terminal and run:

```bash
git clone https://github.com/viveksingh-docs/technical-writing-portfolio.git
cd technical-writing-portfolio
python3 api/mock_server.py
```

The terminal displays `Demo listening at http://127.0.0.1:8000`. Leave this terminal running.

If port 8000 is already in use, start the server with `--port 8001` and substitute port 8001 in the requests below.

## 2. Inspect permissions

In a second terminal, send a request with the administrator simulation token:

```bash
curl -i http://127.0.0.1:8000/v1/users/usr_1042/permissions \
  -H 'Authorization: Bearer demo-admin' \
  -H 'Accept: application/json'
```

Verify that the response has HTTP status `200 OK` and includes user `usr_1042`, role `Support Agent`, and six module permissions. For example, the support ticket access is edit with the scope assigned, whereas the admin console access is none.

Compare the returned access with the [role matrix](acme-cloud-user-role-permission-matrix.md). The API returns the target user's permissions, not the permissions of the account making the request.

## 3. Reproduce an authorization error

Change only the test token:

```bash
curl -i http://127.0.0.1:8000/v1/users/usr_1042/permissions \
  -H 'Authorization: Bearer demo-support'
```

Expected: `403 Forbidden`. The response error code is `forbidden`. Do not interpret this as a missing user, and do not grant broader permissions merely to bypass the error.

Try these additional combinations:

| User ID | Demo token | Expected status |
| --- | --- | --- |
| invalid | demo-admin | 400 |
| usr_1042 | No token | 401 |
| usr_9999 | demo-admin | 404 |
| usr_1042 | demo-throttled | 429; Retry-After: 60 |

The throttling token intentionally simulates the documented response. It does not impose a genuine request quota.

## 4. Validate the examples

From the repository root, run both checks:

```bash
python3 scripts/validate_samples.py
python3 scripts/test_mock_api.py
```

The first compares documentation examples and fixtures with the OpenAPI contract and checks relative links. The second starts a separate loopback test service on an available port and makes HTTP requests for success and error paths. Both should pass. If you change a response, review the contract, documentation, and tests together before publishing.

Stop the original mock server with Ctrl+C in the first terminal.

## Related resources

- [API reference](acme-cloud-permissions-api.md)
- [OpenAPI specification](api/openapi.json)
- [Mock implementation](api/mock_server.py)
- [Executable API tests](scripts/test_mock_api.py)

This is a standalone, AI-assisted learning demonstration. It shows an approach to evidence-based API documentation; it is not an employer project or a claim of production software development.

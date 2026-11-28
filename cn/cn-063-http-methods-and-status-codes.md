---
course: Computer Networks
module: 8
module_name: "Application Layer"
order: 63
title: "HTTP methods and status codes"
difficulty: Basic
tags: [cn, cn-module-8]
status: todo
---
# HTTP methods and status codes

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 8: Application Layer</span>

> [!abstract] Concept
> An **HTTP method** says **what action** the client wants on a resource (read, create, replace, update, delete). A **status code** in the response says **what happened**, grouped into five classes by the first digit.

## Key Points

- **GET** read; **POST** create / submit; **PUT** replace; **PATCH** partial update; **DELETE** remove; **HEAD** headers only; **OPTIONS** allowed methods (CORS preflight).
- **Safe** methods don't change state: GET, HEAD, OPTIONS.
- **Idempotent** methods give the same result if repeated: GET, HEAD, PUT, DELETE, OPTIONS. POST (and usually PATCH) are not.
- **1xx** informational, **2xx** success, **3xx** redirection, **4xx** client error, **5xx** server error.
- Common codes: 200 OK, 201 Created, 204 No Content, 301 / 302 / 304, 400, 401, 403, 404, 409, 429, 500, 502, 503, 504.
- 401 means not authenticated (who are you?); 403 means authenticated but not allowed.

## Example

| Code | Meaning | Typical cause |
|---|---|---|
| 200 OK | Success | GET returned data |
| 201 Created | New resource made | POST created a user |
| 204 No Content | Success, empty body | DELETE succeeded |
| 301 / 308 | Moved permanently | URL changed for good |
| 302 / 307 | Temporary redirect | Login redirect |
| 304 Not Modified | Use your cached copy | Conditional GET with ETag |
| 400 Bad Request | Malformed request | Invalid JSON |
| 401 Unauthorized | Not authenticated | Missing or expired token |
| 403 Forbidden | Not permitted | Valid user, no access |
| 404 Not Found | No such resource | Wrong URL |
| 409 Conflict | State conflict | Duplicate username |
| 429 Too Many Requests | Rate limited | Too many calls |
| 500 Internal Server Error | Server bug | Unhandled exception |
| 502 Bad Gateway | Bad upstream reply | Proxy can't reach the app |
| 503 Service Unavailable | Overloaded / down | Maintenance |
| 504 Gateway Timeout | Upstream too slow | Slow backend |

## Interview Questions

> [!question]- Difference between PUT and PATCH?
> PUT replaces the entire resource with the request body and is idempotent. PATCH applies a partial update to some fields and isn't guaranteed to be idempotent.

> [!question]- Which HTTP methods are idempotent?
> GET, HEAD, OPTIONS, PUT and DELETE. Repeating them leaves the server in the same state as sending them once. POST is not idempotent.

> [!question]- 401 vs 403?
> 401 Unauthorized means the request lacks valid authentication; 403 Forbidden means the client is authenticated but doesn't have permission for the resource.

---
[[cn-062-http-request-response-model|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-064-http-versions|Next →]]

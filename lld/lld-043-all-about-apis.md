---
course: Low-Level Design
module: 10
module_name: "Best practices in LLD"
order: 43
title: "All About API's"
difficulty: Core
tags: [lld, lld-module-10]
status: todo
---
# All About API's

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 10: Best practices in LLD</span>

> [!abstract] Concept
> In LLD interviews you're often asked to sketch the **API** of the system you design. A good API is **resource-oriented**, **predictable**, **versioned**, **safe to retry**, and returns **consistent errors**. REST over HTTP with JSON is the default; gRPC is common for internal service-to-service calls.

## Key Points

- **Resources as nouns, HTTP verbs as actions:** `GET /orders/42`, `POST /orders`, `PATCH /orders/42`, `DELETE /orders/42`.
- **Status codes:** 200 OK, 201 Created, 204 No Content, 400 Bad Request, 401/403, 404, 409 Conflict, 422, 429 Too Many Requests, 5xx.
- **Versioning:** in the path (`/v1/`) or a header; never break existing clients silently.
- **Pagination:** cursor-based (`?cursor=abc&limit=50`) scales better than offset for large or changing data.
- **Idempotency:** GET/PUT/DELETE are idempotent by definition; for POST, accept an `Idempotency-Key` header and store the first result.
- **Errors:** one consistent JSON shape with a machine-readable code, human message and request ID.
- Also: filtering/sorting via query params, rate limiting, authentication (OAuth2/JWT), and documenting with OpenAPI.

## Example

```http
POST /v1/payments HTTP/1.1
Idempotency-Key: 7f3c1e9a-2b4d-4c11-9a0e-55e2d1b0c7aa
Content-Type: application/json

{ "walletId": "w_123", "amount": 2500, "currency": "INR" }
```

```http
HTTP/1.1 201 Created
Location: /v1/payments/p_789

{ "id": "p_789", "status": "SUCCEEDED", "amount": 2500 }
```

Consistent error body:

```json
{
  "error": {
    "code": "INSUFFICIENT_FUNDS",
    "message": "Wallet w_123 has 1200, needs 2500",
    "requestId": "req_5d2a"
  }
}
```

Cursor pagination:

```http
GET /v1/orders?limit=2&cursor=eyJpZCI6MTAwfQ HTTP/1.1
```

```json
{ "items": [ { "id": 101 }, { "id": 102 } ], "nextCursor": "eyJpZCI6MTAyfQ" }
```

## Interview Questions

> [!question]- How do you make a POST endpoint safe to retry?
> Require an Idempotency-Key header. The server stores the key with the first request's result; a retry with the same key returns the stored result instead of executing the operation again.

> [!question]- Offset vs cursor pagination?
> Offset (?page=5) is simple but slow for deep pages and returns duplicates or gaps when rows are inserted. Cursor pagination encodes the position (e.g. last seen ID), so each page is an index seek and stable under concurrent writes.

> [!question]- Which status code for a duplicate resource or a version conflict?
> 409 Conflict. Use 422 for semantically invalid input, 400 for malformed requests and 429 when the client is rate limited.

---
[[lld-042-building-resilient-systems|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-044-database-design-and-integration|Next →]]

---
course: Computer Networks
module: 8
module_name: "Application Layer"
order: 68
title: "Rest API's"
difficulty: Core
tags: [cn, cn-module-8]
status: todo
---
# Rest API's

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 8: Application Layer</span>

> [!abstract] Concept
> **REST (Representational State Transfer)** is an architectural style for web APIs. Everything is a **resource** identified by a **URL**, clients manipulate resources with **standard HTTP methods**, and each request is **stateless**. Responses are usually **JSON** representations of resources.

## Key Points

- Use nouns for resources and HTTP methods for actions: `GET /users/42`, not `GET /getUser?id=42`.
- Constraints: client-server, **stateless**, **cacheable**, **uniform interface**, layered system (code-on-demand optional).
- Use status codes properly: 201 for creation, 404 for missing, 409 for conflicts.
- Support **filtering, sorting and pagination** via query strings: `GET /orders?status=paid&page=2&limit=20`.
- Version the API (`/v1/...` or a header) so changes don't break clients.
- Make writes safe to retry: PUT and DELETE are idempotent; use **idempotency keys** for POST.
- Alternatives: **GraphQL** (client picks fields) and **gRPC** (binary, HTTP/2, schema-first).

## Example

| Action | Method + URL | Success status |
|---|---|---|
| List users | `GET /v1/users?page=1` | 200 |
| Get one user | `GET /v1/users/42` | 200 |
| Create user | `POST /v1/users` | 201 + `Location` header |
| Replace user | `PUT /v1/users/42` | 200 / 204 |
| Update a field | `PATCH /v1/users/42` | 200 |
| Delete user | `DELETE /v1/users/42` | 204 |
| A user's orders | `GET /v1/users/42/orders` | 200 |

## Interview Questions

> [!question]- What makes an API RESTful?
> It models data as resources with URLs, uses standard HTTP methods and status codes, keeps requests stateless, supports caching, and follows a uniform interface.

> [!question]- Why should REST APIs be stateless?
> Every request contains everything needed to handle it, so any server can handle any request. That makes horizontal scaling, load balancing and failure recovery simple.

> [!question]- REST vs GraphQL?
> REST exposes fixed endpoints per resource, which may over- or under-fetch data. GraphQL exposes one endpoint where clients specify exactly which fields they need, at the cost of more complex caching and server logic.

---
[[cn-067-cookies-sessions-and-tokens|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-069-websockets|Next →]]

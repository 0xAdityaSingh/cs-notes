---
course: Computer Networks
module: 8
module_name: "Application Layer"
order: 67
title: "Cookies, Sessions, and tokens"
difficulty: Core
tags: [cn, cn-module-8]
status: todo
---
# Cookies, Sessions, and tokens

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 8: Application Layer</span>

> [!abstract] Concept
> HTTP is stateless, so apps add state on top. A **cookie** is a small piece of data the server asks the browser to store and send back automatically. A **session** keeps user state **on the server**, with only a session ID in a cookie. A **token** (such as a **JWT**) carries signed claims **to the client**, which sends it with each request, so the server doesn't need to store session state.

## Key Points

- `Set-Cookie: sid=abc; HttpOnly; Secure; SameSite=Lax; Max-Age=3600`.
- **HttpOnly** blocks JavaScript access (limits XSS theft); **Secure** sends only over HTTPS; **SameSite** limits cross-site sending (CSRF defence).
- **Server-side sessions:** easy revocation, but need shared storage (e.g. Redis) when you have many servers.
- **JWT:** `header.payload.signature`, base64url encoded and signed (HS256, RS256). **Not encrypted**: don't put secrets in it.
- Tokens are stateless and scale easily, but are hard to revoke → short-lived **access tokens** + long-lived **refresh tokens**.
- Tokens usually go in the `Authorization: Bearer <token>` header; storing them in localStorage exposes them to XSS.

## Example

```mermaid
sequenceDiagram
    participant B as Browser
    participant S as Server
    participant R as Session store
    B->>S: POST /login (username, password)
    S->>R: create session sid=abc for user 42
    S-->>B: Set-Cookie: sid=abc (HttpOnly, Secure)
    B->>S: GET /profile (Cookie: sid=abc)
    S->>R: look up sid=abc
    R-->>S: user 42
    S-->>B: 200 profile data
```

| | Server session + cookie | JWT token |
|---|---|---|
| State stored | Server | Client (signed token) |
| Revoke a login | Delete the session | Hard (wait for expiry or keep a denylist) |
| Scaling | Needs shared store | Stateless, any server can verify |
| Size per request | Small ID | Larger token |

## Interview Questions

> [!question]- Difference between a cookie and a session?
> A cookie is data stored in the browser and sent with every request to that site. A session is state stored on the server; usually only its ID is kept in a cookie.

> [!question]- What is a JWT and is it encrypted?
> A JSON Web Token: a base64url-encoded header and payload of claims plus a signature. It's signed, so tampering is detected, but it's not encrypted; anyone can read the payload.

> [!question]- How do you protect cookies from XSS and CSRF?
> Set HttpOnly so scripts can't read them, Secure so they're only sent over HTTPS, and SameSite (Lax or Strict) so they aren't sent on cross-site requests; add CSRF tokens for state-changing requests.

---
[[cn-066-https-and-tls|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-068-rest-apis|Next →]]

---
course: Computer Networks
module: 14
module_name: "Network Performance"
order: 144
title: "CDN Caching and Lifestyle"
difficulty: 
tags: [cn, cn-module-14]
status: todo
---
# CDN Caching and Lifestyle

<span class="badge topic">Computer Networks</span> <span class="badge topic">Module 14: Network Performance</span>

> [!abstract] Concept
> A **CDN (Content Delivery Network)** caches content on **edge servers** close to users, so most requests are answered nearby instead of travelling to the **origin** server. The **cache lifecycle** covers how an object gets into the edge cache (**miss → fetch → store**), how long it stays **fresh** (TTL), how it's **revalidated** when stale, and how it's **purged** or **evicted**.

## Key Points

- **Cache hit:** served from the edge. **Miss:** the edge fetches from origin (or a mid-tier shield), stores it, then serves it.
- Freshness from headers: `Cache-Control: max-age` / `s-maxage`, `Expires`; `no-store` and `private` prevent shared caching.
- **Revalidation:** stale objects are checked with `ETag` / `If-None-Match` or `Last-Modified`; origin replies `304 Not Modified` if unchanged.
- `stale-while-revalidate` serves the stale copy while refreshing in the background.
- **Invalidation:** purge by URL or tag, or use **versioned file names** (`app.3f9a.js`) for instant, safe updates.
- **Eviction:** LRU-style removal when edge storage is full.
- **Cache hit ratio** is the key metric: higher means less origin load and lower latency.

## Example

```mermaid
sequenceDiagram
    participant U as User
    participant E as CDN edge
    participant O as Origin
    U->>E: GET /logo.png
    E->>O: cache miss: fetch
    O-->>E: 200, Cache-Control: max-age=3600, ETag "v1"
    E-->>U: 200 (stored at edge)
    U->>E: GET /logo.png (within 1 hour)
    E-->>U: 200 cache hit
    U->>E: GET /logo.png (after expiry)
    E->>O: If-None-Match "v1"
    O-->>E: 304 Not Modified
    E-->>U: 200 (TTL renewed)
```

**Hit ratio:** with 1,000,000 requests and a 95% hit ratio, the origin only sees **50,000** requests.

## Interview Questions

> [!question]- How does a CDN reduce latency?
> It serves cached content from edge servers geographically close to users, cutting round-trip time, and it offloads the origin so the origin responds faster for the remaining requests.

> [!question]- How does a CDN decide how long to cache an object?
> From the origin's caching headers: Cache-Control max-age or s-maxage (or Expires) set the TTL, while no-store or private forbid shared caching. CDN configuration can override them.

> [!question]- How do you update a cached asset immediately?
> Purge it from the CDN by URL or tag, or better, use versioned file names (content hashes) so the new version has a new URL and the old cached copy is simply never requested again.

---
[[cn-143-load-balancing-algorithms|← Prev]] · [[00-cn-index|Computer Networks]]

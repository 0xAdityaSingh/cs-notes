---
course: Computer Networks
module: 14
module_name: "Network Performance"
order: 135
title: "Fixed Window Counter - Rate Limiting Algo"
difficulty: Core
tags: [cn, cn-module-14]
status: todo
---
# Fixed Window Counter - Rate Limiting Algo

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 14: Network Performance</span>

> [!abstract] Concept
> The **fixed window counter** splits time into fixed windows (e.g. each minute) and keeps **one counter per window**. Each request increments the counter; once it reaches the limit, further requests in that window are rejected. When the next window starts, the counter resets to zero.

## Key Points

- Memory: one counter per key. Time: O(1) per request.
- Very simple; easy to implement with Redis `INCR` + `EXPIRE`.
- **Boundary burst problem:** a client can send a full limit at the end of one window and another full limit at the start of the next, so up to **2× the limit** in a short span.
- Counters reset abruptly, so traffic often spikes right after each window boundary.
- Good enough for coarse limits (daily quotas).

## Example

```cpp
class FixedWindowLimiter {
    int limit;
    long long window, windowStart = -1;
    int count = 0;
public:
    FixedWindowLimiter(int limit, long long window) : limit(limit), window(window) {}
    bool allow(long long now) {
        long long start = now / window * window;  // window this request falls in
        if (start != windowStart) { windowStart = start; count = 0; }
        if (count < limit) { count++; return true; }
        return false;
    }
};
```

**Trace:** limit 3 per 10-second window.

| Time (s) | 1 | 2 | 3 | 4 | 9 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|
| Window | 0–10 | 0–10 | 0–10 | 0–10 | 0–10 | 10–20 | 10–20 | 10–20 | 10–20 |
| Result | allow | allow | allow | reject | reject | allow | allow | allow | reject |

**Boundary burst:** requests at 7, 8, 9, 10, 11, 12 are **all allowed**: 6 requests in 6 seconds against a limit of 3 per 10 s.

## Interview Questions

> [!question]- How does the fixed window counter work?
> Time is split into fixed windows; each key has a counter for the current window that increments per request and resets when a new window starts. Requests beyond the limit in a window are rejected.

> [!question]- What is the main flaw of the fixed window algorithm?
> Bursts at window boundaries: a client can use the full limit at the end of one window and again at the start of the next, sending up to twice the limit in a short period.

> [!question]- How would you implement it with Redis?
> INCR a key like `rate:{user}:{windowStart}`; if the result is 1, set an EXPIRE of one window; reject when the value exceeds the limit.

---
[[cn-134-rate-limiting|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-136-sliding-window-log-rate-limiting-algo|Next →]]

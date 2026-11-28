---
course: Computer Networks
module: 14
module_name: "Network Performance"
order: 136
title: "Sliding Window Log - Rate Limiting Algo"
difficulty: Core
tags: [cn, cn-module-14]
status: todo
---
# Sliding Window Log - Rate Limiting Algo

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 14: Network Performance</span>

> [!abstract] Concept
> The **sliding window log** stores the **timestamp of every accepted request** per client. For each new request it removes timestamps older than one window, and allows the request only if fewer than `limit` timestamps remain. This enforces the limit over **any** rolling window exactly, with no boundary bursts.

## Key Points

- Exact: at most `limit` requests in any window-length interval.
- Memory: O(limit) timestamps per key, which is expensive for high limits or many clients.
- Time: amortised O(1) with a deque (pop expired from the front).
- Variant choice: this version logs only accepted requests; logging rejected ones too punishes clients that keep retrying.
- Redis implementation: a sorted set per key (`ZREMRANGEBYSCORE`, `ZCARD`, `ZADD`).

## Example

```cpp
#include <deque>

class SlidingLogLimiter {
    int limit;
    long long window;
    std::deque<long long> log;  // timestamps of accepted requests
public:
    SlidingLogLimiter(int limit, long long window) : limit(limit), window(window) {}
    bool allow(long long now) {
        while (!log.empty() && log.front() <= now - window) log.pop_front();  // drop expired
        if ((int)log.size() < limit) { log.push_back(now); return true; }
        return false;
    }
};
```

**Trace:** limit 3 per 10 seconds, the same boundary burst that fooled the fixed window.

| Time (s) | 7 | 8 | 9 | 10 | 11 | 12 | 17 | 18 |
|---|---|---|---|---|---|---|---|---|
| Log before check | – | 7 | 7, 8 | 7, 8, 9 | 7, 8, 9 | 7, 8, 9 | 8, 9 | 9, 17 |
| Result | allow | allow | allow | reject | reject | reject | allow | allow |

At 17 the entry for 7 has expired (7 ≤ 17 − 10), so there's room again.

## Interview Questions

> [!question]- How does the sliding window log work?
> It keeps a log of request timestamps per client. On each request it discards timestamps older than the window and allows the request only if the remaining count is below the limit, then records the new timestamp.

> [!question]- What is its advantage over the fixed window counter?
> It's exact over every rolling window, so there are no boundary bursts.

> [!question]- What is its disadvantage?
> Memory: it stores a timestamp for every request in the window, so it scales poorly for large limits or huge numbers of clients.

---
[[cn-135-fixed-window-counter-rate-limiting-algo|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-137-sliding-window-counter-rate-limiting-algo|Next →]]

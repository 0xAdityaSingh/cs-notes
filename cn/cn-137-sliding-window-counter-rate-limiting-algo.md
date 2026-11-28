---
course: Computer Networks
module: 14
module_name: "Network Performance"
order: 137
title: "Sliding Window Counter - Rate Limiting Algo"
difficulty: Core
tags: [cn, cn-module-14]
status: todo
---
# Sliding Window Counter - Rate Limiting Algo

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 14: Network Performance</span>

> [!abstract] Concept
> The **sliding window counter** is a cheap approximation of the sliding log. It keeps only **two counters**: the previous window's count and the current window's count. It estimates the requests in the last full window as `previous × (portion of the previous window still inside the rolling window) + current`, and allows the request if that estimate is below the limit.

## Key Points

- Estimate = `prev × (1 − elapsed / window) + curr`, where `elapsed` is the time since the current window started.
- Memory: two counters per key; time: O(1).
- Smooths out the fixed window's boundary bursts.
- Approximate: assumes requests in the previous window were evenly spread.
- Used by large API platforms (Cloudflare reported very low error versus an exact log).

## Example

```cpp
class SlidingWindowCounter {
    int limit;
    long long window, currStart = 0;
    int curr = 0, prev = 0;
public:
    SlidingWindowCounter(int limit, long long window) : limit(limit), window(window) {}
    bool allow(long long now) {
        long long start = now / window * window;
        if (start != currStart) {
            prev = (start - currStart == window) ? curr : 0;  // keep only the adjacent window
            curr = 0;
            currStart = start;
        }
        double weight = 1.0 - double(now - start) / window;  // share of previous window still inside
        if (prev * weight + curr < limit) { curr++; return true; }
        return false;
    }
};
```

**Trace:** limit 10 per minute. The previous minute (0–60 s) accepted **8** requests.

| Time (s) | Weight of previous | Estimate before | Result | Current count after |
|---|---|---|---|---|
| 61 | 0.983 | 8 × 0.983 + 0 = 7.87 | allow | 1 |
| 62 | 0.967 | 7.73 + 1 = 8.73 | allow | 2 |
| 63 | 0.950 | 7.60 + 2 = 9.60 | allow | 3 |
| 75 | 0.750 | 6.00 + 3 = 9.00 | allow | 4 |
| 76 | 0.733 | 5.87 + 4 = 9.87 | allow | 5 |
| 77 | 0.717 | 5.73 + 5 = 10.73 | **reject** | 5 |

## Interview Questions

> [!question]- How does the sliding window counter estimate the request count?
> Count = previous window's count × the fraction of the previous window that overlaps the rolling window + the current window's count.

> [!question]- Why use it instead of the sliding window log?
> It needs only two counters per key instead of a timestamp per request, while still smoothing out the boundary bursts of a fixed window.

> [!question]- What assumption makes it approximate?
> It assumes requests in the previous window were spread evenly over that window. If they were bunched at one end, the estimate can be off.

---
[[cn-136-sliding-window-log-rate-limiting-algo|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-138-token-bucket-rate-limiting-algo|Next →]]

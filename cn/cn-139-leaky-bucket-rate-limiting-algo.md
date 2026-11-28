---
course: Computer Networks
module: 14
module_name: "Network Performance"
order: 139
title: "Leaky Bucket - Rate Limiting Algo"
difficulty: Core
tags: [cn, cn-module-14]
status: todo
---
# Leaky Bucket - Rate Limiting Algo

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 14: Network Performance</span>

> [!abstract] Concept
> The **leaky bucket** treats incoming requests like water poured into a bucket with a hole: requests are queued in the bucket and **leak out at a constant rate**. If the bucket is full, new requests **overflow and are dropped**. The result is a perfectly smooth output rate, no matter how bursty the input.

## Key Points

- Parameters: **capacity** (queue size) and **leak rate** (fixed processing rate).
- As a **queue**: accepted requests are processed FIFO at the leak rate.
- As a **meter** (below): track the water level, drain it over time, reject when full.
- Output is constant-rate: great for protecting a backend that can only handle N requests/s.
- Bursts are delayed or dropped rather than passed through, so latency can rise.
- Used for traffic shaping, and by nginx `limit_req` (leaky-bucket style).

## Example

```cpp
#include <algorithm>

class LeakyBucket {
    double capacity, leakRate, level = 0, last = 0;  // level = requests waiting in the bucket
public:
    LeakyBucket(double capacity, double leakRate) : capacity(capacity), leakRate(leakRate) {}
    bool allow(double now) {
        level = std::max(0.0, level - (now - last) * leakRate);  // drained at a constant rate
        last = now;
        if (level + 1 <= capacity) { level += 1; return true; }
        return false;  // bucket full: overflow is dropped
    }
};
```

**Trace:** capacity 3, leak rate 1 request per second.

| Time (s) | Level after draining | Result | Level after |
|---|---|---|---|
| 0 | 0 | allow | 1 |
| 0 | 1 | allow | 2 |
| 0 | 2 | allow | 3 |
| 0 | 3 | **reject** (full) | 3 |
| 0.5 | 2.5 | **reject** (2.5 + 1 > 3) | 2.5 |
| 1.0 | 2 | allow | 3 |
| 1.0 | 3 | **reject** | 3 |
| 4.0 | 0 | allow | 1 |

## Interview Questions

> [!question]- How does the leaky bucket algorithm work?
> Incoming requests enter a fixed-size bucket (queue) and are processed at a constant rate; requests that arrive when the bucket is full are dropped.

> [!question]- What is the leaky bucket good for?
> Producing a smooth, constant output rate, e.g. protecting a backend or link that can only handle a fixed rate.

> [!question]- What's the downside of the leaky bucket?
> It doesn't allow bursts: a sudden spike of legitimate requests is queued (adding latency) or dropped, even if the system was idle just before.

---
[[cn-138-token-bucket-rate-limiting-algo|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-140-concurrency-limiter-rate-limiting-algo|Next →]]

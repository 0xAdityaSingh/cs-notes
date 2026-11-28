---
course: Computer Networks
module: 14
module_name: "Network Performance"
order: 138
title: "Token Bucket - Rate Limiting Algo"
difficulty: Core
tags: [cn, cn-module-14]
status: todo
---
# Token Bucket - Rate Limiting Algo

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 14: Network Performance</span>

> [!abstract] Concept
> The **token bucket** holds up to `capacity` tokens and refills at a steady `rate` (tokens per second). Each request **takes one token**; if the bucket is empty, the request is rejected (or waits). Because tokens accumulate while the client is idle, it **allows bursts** up to the bucket size while enforcing the average rate over time.

## Key Points

- Two parameters: **capacity** (max burst) and **refill rate** (sustained rate).
- Refill lazily: add `elapsed × rate` tokens on each request, capped at capacity.
- Memory: two numbers per key (tokens, last refill time); O(1) per request.
- Allows short bursts, which suits real user traffic.
- Used by AWS API Gateway, Stripe, and in traffic shaping and policing.
- Requests can cost more than one token (weighted limits).

## Example

```cpp
#include <algorithm>

class TokenBucket {
    double capacity, tokens, rate, last = 0;  // rate = tokens added per second
public:
    TokenBucket(double capacity, double rate) : capacity(capacity), tokens(capacity), rate(rate) {}
    bool allow(double now) {
        tokens = std::min(capacity, tokens + (now - last) * rate);  // refill for elapsed time
        last = now;
        if (tokens >= 1) { tokens -= 1; return true; }
        return false;
    }
};
```

**Trace:** capacity 4, refill 1 token per second, bucket starts full.

| Time (s) | Requests | Tokens after refill | Allowed | Rejected | Tokens left |
|---|---|---|---|---|---|
| 0 | 5 | 4 | 4 | 1 | 0 |
| 1.0 | 1 | 1 | 1 | 0 | 0 |
| 1.5 | 1 | 0.5 | 0 | 1 | 0.5 |
| 2.0 | 1 | 1 | 1 | 0 | 0 |
| 6.0 | 5 | 4 (capped) | 4 | 1 | 0 |

The burst of 4 at t = 0 is fine; after that the client gets about 1 request per second.

## Interview Questions

> [!question]- How does the token bucket algorithm work?
> Tokens are added at a fixed rate up to a maximum capacity. Each request consumes a token; requests that find no token are rejected or delayed.

> [!question]- What do the two parameters control?
> Capacity sets the largest burst allowed; the refill rate sets the long-term average rate.

> [!question]- Token bucket vs leaky bucket?
> Token bucket allows bursts up to the bucket size as long as the average rate is respected. Leaky bucket outputs at a constant rate, smoothing bursts out (or dropping them when the queue is full).

---
[[cn-137-sliding-window-counter-rate-limiting-algo|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-139-leaky-bucket-rate-limiting-algo|Next →]]

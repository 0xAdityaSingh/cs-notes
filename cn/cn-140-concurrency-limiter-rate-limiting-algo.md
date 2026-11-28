---
course: Computer Networks
module: 14
module_name: "Network Performance"
order: 140
title: "Concurrency Limiter - Rate Limiting Algo"
difficulty: Pro
tags: [cn, cn-module-14]
status: todo
---
# Concurrency Limiter - Rate Limiting Algo

<span class="badge pro">Pro</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 14: Network Performance</span>

> [!abstract] Concept
> A **concurrency limiter** caps how many requests are **in progress at the same time**, rather than how many arrive per second. A request must **acquire a slot** before it starts and **release** it when it finishes; if all slots are busy, it's rejected (or queued). It directly protects resources whose capacity is "N things at once": DB connections, worker threads, expensive endpoints.

## Key Points

- Limits **in-flight** work, so slow requests automatically reduce the admission rate.
- Implementation: a counter or semaphore; acquire on start, release on finish (always, even on errors).
- Complements per-second limiters: 100 req/s of 5-second requests means 500 in flight.
- **Adaptive** versions adjust the limit from observed latency (e.g. Netflix's concurrency-limits, TCP-Vegas-style).
- Related to **Little's law**: in-flight = arrival rate × average latency.
- Must release slots reliably (RAII, `finally`), or leaked slots slowly block everything.

## Example

```cpp
#include <atomic>

class ConcurrencyLimiter {
    int maxInFlight;
    std::atomic<int> inFlight{0};
public:
    explicit ConcurrencyLimiter(int maxInFlight) : maxInFlight(maxInFlight) {}
    bool tryAcquire() {
        int cur = inFlight.load();
        while (cur < maxInFlight)
            if (inFlight.compare_exchange_weak(cur, cur + 1)) return true;  // reserve a slot
        return false;
    }
    void release() { inFlight--; }
};
```

**Trace:** max 2 in flight. R1 arrives at 0 (takes 4 s), R2 at 1 (2 s), R3 at 2 (3 s), R4 at 3 (3 s), R5 at 5 (2 s).

![[gantt-1da323c4.svg]]

R3 arrives at t = 2 while R1 and R2 hold both slots, so it's **rejected**. R4 gets R2's slot as it frees at t = 3, and R5 gets R1's slot.

## Interview Questions

> [!question]- How is a concurrency limiter different from a rate limiter?
> A rate limiter caps requests per unit time; a concurrency limiter caps how many requests are being processed simultaneously, regardless of arrival rate.

> [!question]- When is a concurrency limiter the better choice?
> When the scarce resource is parallel capacity (connections, threads, memory per request) or request durations vary a lot, because slow requests then automatically reduce how many new ones are admitted.

> [!question]- What's a common bug when implementing one?
> Not releasing the slot on every path (errors, timeouts, exceptions). Leaked slots gradually reduce capacity until everything is rejected. Use RAII or finally blocks.

---
[[cn-139-leaky-bucket-rate-limiting-algo|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-141-load-balancing-fundamentals|Next →]]

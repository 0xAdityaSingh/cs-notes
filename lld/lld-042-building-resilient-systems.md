---
course: Low-Level Design
module: 9
module_name: "Exceptions and Error Handling"
order: 42
title: "Building Resilient Systems"
difficulty: Pro
tags: [lld, lld-module-9]
status: todo
---
# Building Resilient Systems

<span class="badge pro">Pro</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 9: Exceptions and Error Handling</span>

> [!abstract] Concept
> **Resilient** systems keep working, or fail gracefully, when dependencies are slow or down. The core toolkit: **timeouts** so calls don't hang, **retries with exponential backoff and jitter** for transient errors, **circuit breakers** to stop hammering a failing service, **bulkheads** to isolate failures, **idempotency** so retries are safe, and **fallbacks** when all else fails.

## Key Points

- **Timeouts:** every remote call needs one; no timeout means a slow dependency eventually blocks all your threads.
- **Retries:** only for transient errors (timeouts, 503) and only on **idempotent** operations; cap the attempts.
- **Exponential backoff + jitter:** delay = random(0, base · 2^attempt), capped. Jitter prevents synchronized retry storms.
- **Circuit breaker:** CLOSED → (failures exceed threshold) → OPEN (fail fast) → (cool-down) → HALF-OPEN (trial call) → CLOSED or OPEN.
- **Bulkhead:** separate thread pools / connection pools per dependency so one slow service can't starve the rest.
- **Idempotency keys:** the server stores the result per key, so a retried request returns the same result instead of charging twice.
- **Fallbacks / graceful degradation:** cached data, default values, or a reduced feature set.

## Example

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Closed
    Closed --> Open: failures reach threshold
    Open --> HalfOpen: cool-down elapsed
    HalfOpen --> Closed: trial call succeeds
    HalfOpen --> Open: trial call fails
```

A circuit breaker with an injectable clock (so the demo is deterministic) plus backoff with jitter:

```cpp
#include <algorithm>
#include <chrono>
#include <functional>
#include <iostream>
#include <random>
#include <stdexcept>

class CircuitBreaker {
public:
    enum class State { Closed, Open, HalfOpen };
    using Clock = std::function<long long()>;     // milliseconds

    CircuitBreaker(int threshold, long long coolDownMs, Clock now)
        : threshold(threshold), coolDownMs(coolDownMs), now(std::move(now)) {}

    template <class F>
    bool call(F f) {
        if (state == State::Open) {
            if (now() - openedAt < coolDownMs) return false;   // fail fast
            state = State::HalfOpen;                            // allow one trial
        }
        try {
            f();
            failures = 0;
            state = State::Closed;
            return true;
        } catch (const std::exception&) {
            if (state == State::HalfOpen || ++failures >= threshold) {
                state = State::Open;
                openedAt = now();
            }
            return false;
        }
    }
    State getState() const { return state; }

private:
    int threshold;
    long long coolDownMs;
    Clock now;
    State state = State::Closed;
    int failures = 0;
    long long openedAt = 0;
};

// Full-jitter exponential backoff: random in [0, min(cap, base * 2^attempt)]
long long backoffMs(int attempt, long long baseMs, long long capMs, std::mt19937& rng) {
    long long ceiling = std::min(capMs, baseMs << attempt);
    return std::uniform_int_distribution<long long>(0, ceiling)(rng);
}

int main() {
    long long fakeTime = 0;
    CircuitBreaker cb(3, 1000, [&] { return fakeTime; });
    bool serviceUp = false;
    auto remote = [&] { if (!serviceUp) throw std::runtime_error("503"); };

    for (int i = 0; i < 3; ++i) cb.call(remote);                  // 3 failures
    bool openNow = cb.getState() == CircuitBreaker::State::Open;
    bool rejected = !cb.call(remote);                              // fails fast while open

    fakeTime += 1500;                                              // cool-down passes
    serviceUp = true;
    bool recovered = cb.call(remote) && cb.getState() == CircuitBreaker::State::Closed;

    std::mt19937 rng(42);
    bool backoffOk = true;
    for (int a = 0; a < 6; ++a) {
        long long d = backoffMs(a, 100, 2000, rng);
        backoffOk = backoffOk && d >= 0 && d <= std::min(2000LL, 100LL << a);
        std::cout << "attempt " << a << " wait " << d << " ms\n";
    }
    std::cout << std::boolalpha << "open=" << openNow << " rejected=" << rejected
              << " recovered=" << recovered << "\n";
    return (openNow && rejected && recovered && backoffOk) ? 0 : 1;
}
```

## Interview Questions

> [!question]- Why add jitter to exponential backoff?
> Without jitter, many clients that failed at the same moment retry at exactly the same times, creating synchronized load spikes (a thundering herd). Randomising the delay spreads retries out.

> [!question]- Explain the circuit breaker states.
> Closed: calls pass through and failures are counted. Open: calls fail immediately without touching the dependency, for a cool-down period. Half-open: a trial call is allowed; success closes the circuit, failure reopens it.

> [!question]- Why must retried operations be idempotent?
> A request may have succeeded even though the response was lost. If the operation isn't idempotent (e.g. 'charge $10'), a retry performs it twice. Idempotency keys or naturally idempotent operations make retries safe.

---
[[lld-041-exception-handling-lld|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-043-all-about-apis|Next →]]

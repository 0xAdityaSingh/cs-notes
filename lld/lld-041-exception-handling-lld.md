---
course: Low-Level Design
module: 9
module_name: "Exceptions and Error Handling"
order: 41
title: "Exception Handling (LLD)"
difficulty: Core
tags: [lld, lld-module-9]
status: todo
---
# Exception Handling (LLD)

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 9: Exceptions and Error Handling</span>

> [!abstract] Concept
> Good LLD separates **expected failures** (invalid input, insufficient balance, slot full) from **unexpected failures** (bugs, broken invariants) and handles each in the right place. In C++ you can signal errors with **exceptions**, **error codes / result types** (`std::optional`, `std::variant`, C++23 `std::expected`), or **assertions** for programmer errors. Whatever you pick, keep it **consistent** and make cleanup automatic with **RAII**.

## Key Points

- Throw exceptions for **exceptional** conditions that the immediate caller can't handle; return results for **expected** outcomes.
- Create a small **domain exception hierarchy** (`DomainError` → `InsufficientFunds`, `SlotUnavailable`) deriving from `std::runtime_error`.
- Catch **by const reference**; catch at boundaries (API handler, worker loop), not everywhere.
- **RAII** (smart pointers, lock guards) guarantees cleanup during stack unwinding.
- Exception-safety guarantees: **no-throw**, **strong** (commit or roll back), **basic** (no leaks, valid state).
- Never swallow exceptions silently; log with context and translate to a user-facing error at the boundary.
- Destructors and move constructors should be `noexcept`.

## Example

```cpp
#include <iostream>
#include <stdexcept>
#include <string>

struct DomainError : std::runtime_error {
    using std::runtime_error::runtime_error;
};
struct InsufficientFunds : DomainError {
    InsufficientFunds(long long need, long long have)
        : DomainError("insufficient funds: need " + std::to_string(need) + ", have " + std::to_string(have)) {}
};
struct InvalidAmount : DomainError {
    InvalidAmount() : DomainError("amount must be positive") {}
};

class Wallet {
public:
    void debit(long long amount) {
        if (amount <= 0) throw InvalidAmount();
        if (amount > balance) throw InsufficientFunds(amount, balance);
        balance -= amount;                       // only mutate after all checks: strong guarantee
    }
    long long balance = 100;
};

// API boundary: translate domain errors into responses
int handleDebit(Wallet& w, long long amount) {
    try {
        w.debit(amount);
        return 200;
    } catch (const InsufficientFunds& e) {
        std::cout << "402: " << e.what() << "\n";
        return 402;
    } catch (const DomainError& e) {
        std::cout << "400: " << e.what() << "\n";
        return 400;
    }
}

int main() {
    Wallet w;
    int a = handleDebit(w, 30);    // 200
    int b = handleDebit(w, 500);   // 402
    int c = handleDebit(w, -5);    // 400
    return (a == 200 && b == 402 && c == 400 && w.balance == 70) ? 0 : 1;
}
```

## Interview Questions

> [!question]- When should you use exceptions vs return codes?
> Use exceptions for unexpected or unrecoverable-at-this-level failures that should propagate up to a boundary. Use return values (optional, expected, status codes) for outcomes the caller routinely handles, like 'not found' or validation results.

> [!question]- What is the strong exception guarantee?
> If an operation throws, the program state is rolled back to exactly what it was before the call. It's usually achieved by doing all fallible work first and committing with non-throwing operations.

> [!question]- Why catch exceptions by const reference?
> Catching by value copies the exception and slices derived types down to the base class; catching by const reference avoids the copy and preserves the dynamic type.

---
[[lld-040-dependency-injection|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-042-building-resilient-systems|Next →]]

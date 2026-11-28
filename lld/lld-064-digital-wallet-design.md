---
course: Low-Level Design
module: 13
module_name: "Interview Problems (Part-3)"
order: 64
title: "Digital Wallet Design"
difficulty: Core
tags: [lld, lld-module-13]
status: todo
---
# Digital Wallet Design

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 13: Interview Problems (Part-3)</span>

> [!abstract] Concept
> Design a **digital wallet** (like Paytm or PayPal balance): users hold a balance, **add money** from a bank or card, **transfer** money to other users, **pay merchants**, and see a **transaction history**. Money movement must be **correct under concurrency**: no lost updates, no negative balances, no double spending, and no deadlocks when two users pay each other at the same time.

## Key Points

- **Functional:** create wallet, add money (top-up), transfer user → user, pay merchant, withdraw to bank, view history and balance.
- **Non-functional:** strong consistency for balances, idempotent requests (retries must not double-charge), auditability, low latency.
- **Core entities:** `User`, `Wallet` (balance, currency, version), `Transaction` (id, from, to, amount, status, timestamp), `PaymentMethod` (card, UPI, bank), `WalletService`.
- **Transfer = one atomic unit:** debit A and credit B together, or neither. Record a `Transaction` with status PENDING → SUCCESS / FAILED.
- **Concurrency:** lock both wallets in a **global order** (by wallet id) or use optimistic version checks; see [[lld-065-types-of-locking-mechanism|Types of Locking Mechanism]].
- **Store money as integers** (paise / cents), never floating point.
- **Patterns:** [[lld-025-strategy-pattern|Strategy]] for payment methods, [[lld-024-observer-pattern|Observer]] for notifications, [[lld-011-singleton-design-pattern|Singleton]] (or DI) for the service, [[lld-026-command-pattern|Command]] for reversible transactions.

## Example

```mermaid
classDiagram
    class User {
        +string id
        +string name
        +Wallet wallet
    }
    class Wallet {
        +string id
        +long balance
        +long version
        +credit(amount)
        +debit(amount) bool
    }
    class Transaction {
        +string id
        +string fromWallet
        +string toWallet
        +long amount
        +TxnStatus status
        +time createdAt
    }
    class PaymentMethod {
        <<interface>>
        +pay(amount) bool
    }
    class CardPayment
    class UpiPayment
    class WalletService {
        +addMoney(userId, amount, method)
        +transfer(fromId, toId, amount, requestId) Transaction
        +history(userId) List~Transaction~
    }
    class NotificationService {
        +notify(user, message)
    }
    User "1" --> "1" Wallet
    PaymentMethod <|.. CardPayment
    PaymentMethod <|.. UpiPayment
    WalletService --> Wallet
    WalletService --> Transaction
    WalletService --> PaymentMethod
    WalletService --> NotificationService
```

```mermaid
sequenceDiagram
    participant A as User A
    participant S as WalletService
    participant WA as Wallet A
    participant WB as Wallet B
    participant N as NotificationService
    A->>S: transfer(A, B, 500, requestId)
    S->>S: requestId already processed? return old result
    S->>S: lock wallets in id order
    S->>WA: debit(500)
    WA-->>S: ok (balance enough)
    S->>WB: credit(500)
    S->>S: record Transaction SUCCESS, unlock
    S->>N: notify A and B
    S-->>A: Transaction SUCCESS
```

Full implementation: [[lld-066-digital-wallet-code|Digital Wallet Code]].

## Interview Questions

> [!question]- How do you prevent deadlock when A pays B and B pays A at the same time?
> Always acquire the two wallet locks in a fixed global order, e.g. by wallet id, regardless of who is paying whom. Then both transfers try to lock the same wallet first, so a circular wait can't form. In C++ `std::scoped_lock` (which uses a deadlock-avoidance algorithm) achieves the same.

> [!question]- How do you make a transfer idempotent?
> The client sends a unique request id (idempotency key) with each transfer. The service stores processed ids with their results; a retried request with the same id returns the stored result instead of moving money again.

> [!question]- Why store balances as integers?
> Floating point can't represent most decimal amounts exactly (0.1 + 0.2 != 0.3), so repeated arithmetic drifts. Storing the smallest unit (paise, cents) as an integer keeps every sum exact.

---
[[lld-063-elevator-system-code|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-065-types-of-locking-mechanism|Next →]]

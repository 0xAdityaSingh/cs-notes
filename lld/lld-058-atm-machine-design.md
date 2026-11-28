---
course: Low-Level Design
module: 12
module_name: "Interview Problems (Part-2)"
order: 58
title: "ATM Machine Design"
difficulty: Core
tags: [lld, lld-module-12]
status: todo
---
# ATM Machine Design

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 12: Interview Problems (Part-2)</span>

> [!abstract] Concept
> Design an **ATM** that lets a bank customer insert a card, authenticate with a PIN, check their balance, withdraw cash and deposit money. The machine must hold a limited stock of notes of different denominations, talk to the bank to verify accounts and move money, and never dispense cash unless the account was actually debited.

## Key Points

- **Functional:** insert/eject card, enter PIN (lock card after 3 wrong attempts), check balance, withdraw (amount must be dispensable with the notes in stock), deposit, print a receipt.
- **Non-functional:** correctness of money movement (debit and dispense are atomic: roll back the debit if dispensing fails), security (PIN never stored in the ATM), availability, auditability (every transaction logged).
- **Core entities:** `ATM`, `Card`, `Account`, `BankService` (verifies PIN, debits/credits), `CashDispenser` (chain of note handlers), `ATMState` (Idle, HasCard, Authenticated), `Transaction`.
- **State pattern:** the ATM's allowed operations depend on its state (you can't withdraw before entering a PIN), so each state is a class.
- **Chain of Responsibility:** the cash dispenser passes the remaining amount down a chain of note handlers (2000 → 500 → 100), each handing out as many of its notes as it can.
- **Singleton / dependency injection:** one `BankService` instance shared by the ATM, injected so it can be mocked in tests.

## Example

```mermaid
classDiagram
    class ATM {
        -ATMState* state
        -Card* card
        -BankService* bank
        -CashDispenser* dispenser
        +insertCard(card)
        +enterPin(pin)
        +withdraw(amount)
        +deposit(amount)
        +checkBalance()
        +ejectCard()
        +setState(state)
    }
    class ATMState {
        <<interface>>
        +insertCard(atm, card)
        +enterPin(atm, pin)
        +withdraw(atm, amount)
        +ejectCard(atm)
    }
    class IdleState
    class HasCardState
    class AuthenticatedState
    ATMState <|.. IdleState
    ATMState <|.. HasCardState
    ATMState <|.. AuthenticatedState
    class BankService {
        +verifyPin(card, pin) bool
        +getBalance(account) int
        +debit(account, amount) bool
        +credit(account, amount)
    }
    class Account {
        -string id
        -int balance
    }
    class Card {
        -string number
        -string accountId
    }
    class CashDispenser {
        -NoteHandler* chain
        +canDispense(amount) bool
        +dispense(amount)
    }
    class NoteHandler {
        -int denomination
        -int count
        -NoteHandler* next
        +handle(amount)
    }
    ATM --> ATMState
    ATM --> BankService
    ATM --> CashDispenser
    ATM --> Card
    BankService --> Account
    CashDispenser --> NoteHandler
    NoteHandler --> NoteHandler : next
```

**ATM states:**

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> HasCard: insert card
    HasCard --> Authenticated: correct PIN
    HasCard --> HasCard: wrong PIN (under 3 tries)
    HasCard --> Idle: 3 wrong PINs, card retained
    Authenticated --> Authenticated: balance / withdraw / deposit
    Authenticated --> Idle: eject card
    HasCard --> Idle: eject card
```

**Withdrawal flow:**

```mermaid
sequenceDiagram
    participant U as User
    participant A as ATM
    participant B as BankService
    participant C as CashDispenser
    U->>A: withdraw(3600)
    A->>C: canDispense(3600)
    C-->>A: true (1 x 2000, 3 x 500, 1 x 100)
    A->>B: debit(account, 3600)
    B-->>A: ok
    A->>C: dispense(3600)
    C-->>U: notes
    A-->>U: receipt
```

**Patterns used:** [[lld-028-state-pattern|State]] for the ATM's modes, [[lld-029-chain-of-responsibility|Chain of Responsibility]] for the cash dispenser, and [[lld-011-singleton-design-pattern|Singleton]] (or injected single instance) for the bank service. The code is on [[lld-059-atm-machine-code|ATM Machine Code]].

## Interview Questions

> [!question]- How do you make sure money isn't lost if the dispenser jams after the account is debited?
> Treat debit + dispense as one transaction: check `canDispense` first, debit, then dispense; if dispensing fails, issue a compensating credit (reversal) and log both steps so reconciliation can catch anything missed.

> [!question]- Why use the State pattern instead of if-else on a status field?
> Each operation's behaviour depends on the state. With State classes, each state handles only what's valid for it, adding a new state (e.g. OutOfService) doesn't touch existing code, and invalid operations are rejected in one place.

> [!question]- How does the Chain of Responsibility decide which notes to dispense?
> Each handler takes as many notes of its denomination as possible without exceeding the remaining amount or its stock, then passes the remainder to the next (smaller) handler. If anything is left at the end, the amount can't be dispensed.

---
[[lld-057-pubsub-system-code|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-059-atm-machine-code|Next →]]

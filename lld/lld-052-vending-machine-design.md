---
course: Low-Level Design
module: 11
module_name: "Interview Problems (Part-1)"
order: 52
title: "Vending Machine Design"
difficulty: Core
tags: [lld, lld-module-11]
status: todo
---
# Vending Machine Design

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 11: Interview Problems (Part-1)</span>

> [!abstract] Concept
> Design a **vending machine** that sells products from slots. A user selects a product, inserts coins or notes, and the machine **dispenses** the product and returns **change**. If the product is sold out, the payment is not enough, or the user cancels, the machine **refunds** the money. An operator can restock products and collect cash.

## Key Points

- **Functional:** show products and prices, select a product, accept coins/notes, dispense the product, return change, cancel and refund, restock (operator).
- **Non-functional:** correct money handling (never lose or over-return money), clear behaviour in every state, easy to add new payment types or states.
- **Core entities:** `VendingMachine`, `Inventory`, `Slot` / `Product`, `Coin` (denominations), `State` (Idle, HasMoney, Dispensing), `ChangeCalculator`.
- The machine's behaviour depends on its **state**: inserting a coin in Idle vs HasMoney does different things, so model states explicitly.
- Edge cases: product sold out, insufficient balance, exact change not possible, cancel mid-transaction.
- Change is returned greedily (largest coin first), which is optimal for standard coin systems like 1, 5, 10, 25.

## Example

**Class diagram**

```mermaid
classDiagram
    class VendingMachine {
        -State state
        -Inventory inventory
        -int balance
        -string selected
        +selectProduct(string code)
        +insertCoin(Coin c)
        +cancel()
        +setState(State s)
    }
    class State {
        <<interface>>
        +selectProduct(VendingMachine m, string code)
        +insertCoin(VendingMachine m, Coin c)
        +dispense(VendingMachine m)
        +cancel(VendingMachine m)
    }
    class IdleState
    class HasMoneyState
    class DispensingState
    class Inventory {
        -Map slots
        +getProduct(string code) Product
        +isAvailable(string code) bool
        +reduce(string code)
        +restock(string code, int qty)
    }
    class Product {
        +string code
        +string name
        +int price
    }
    class Coin {
        <<enumeration>>
        PENNY
        NICKEL
        DIME
        QUARTER
    }
    VendingMachine --> State
    VendingMachine --> Inventory
    Inventory --> Product
    State <|.. IdleState
    State <|.. HasMoneyState
    State <|.. DispensingState
    VendingMachine ..> Coin
```

**State transitions**

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> HasMoney: select product
    HasMoney --> HasMoney: insert coin, balance below price
    HasMoney --> Dispensing: balance reaches price
    HasMoney --> Idle: cancel, refund balance
    Dispensing --> Idle: dispense product, return change
```

**Patterns used**
- [[lld-028-state-pattern|State]]: each state class decides what `insertCoin`, `selectProduct` and `cancel` mean, removing big `if (state == ...)` chains.
- [[lld-011-singleton-design-pattern|Singleton]] (optional): one machine controller per physical machine.
- [[lld-025-strategy-pattern|Strategy]]: change calculation or payment method (coins, card) can be swapped.

## Interview Questions

> [!question]- Why use the State pattern for a vending machine?
> The same action means different things in different states (inserting a coin in Idle vs Dispensing). State classes keep each state's rules in one place, make illegal transitions explicit, and adding a new state (e.g. Maintenance) doesn't touch existing ones.

> [!question]- How do you handle a case where exact change can't be returned?
> Before accepting the final coin or dispensing, check if the machine's coin inventory can make the change. If not, reject the transaction (or ask for exact change) and refund the inserted money.

> [!question]- How would you support card payments?
> Introduce a `PaymentMethod` interface (Strategy) with `CoinPayment` and `CardPayment` implementations. The state machine calls `pay(amount)` and doesn't care how payment happens.

---
[[lld-051-traffic-signal-system-code|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-053-vending-machine-code|Next →]]

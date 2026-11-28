---
course: Low-Level Design
module: 6
module_name: "Behavioural Design Patterns"
order: 25
title: "Strategy Pattern"
difficulty: Core
tags: [lld, lld-module-6]
status: todo
---
# Strategy Pattern

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 6: Behavioural Design Patterns</span>

> [!abstract] Concept
> The **Strategy** pattern defines a **family of interchangeable algorithms**, puts each one in its own class behind a common interface, and lets the client (the **context**) **choose or swap the algorithm at run time**. It replaces long `if/else` or `switch` chains on "which algorithm" with composition.

## Key Points

- Participants: **Strategy** interface, **ConcreteStrategies**, **Context** that holds a strategy and delegates to it.
- Follows **Open/Closed**: add a new algorithm by adding a class, not editing the context.
- Favours **composition over inheritance**: the behaviour is a field, not a subclass.
- Strategies can be swapped at run time (`setStrategy`).
- In modern C++ a strategy can simply be a `std::function` / lambda.
- Examples: payment methods, sorting/compression algorithms, pricing/discount rules, route planning (car, walk, bike).

## Example

**Problem:** checkout must support several payment methods, and new ones get added often.

```mermaid
classDiagram
    class PaymentStrategy {
        <<interface>>
        +pay(amount) bool
    }
    class CardPayment {
        -cardNumber string
        +pay(amount) bool
    }
    class UpiPayment {
        -upiId string
        +pay(amount) bool
    }
    class Checkout {
        -strategy PaymentStrategy
        +setStrategy(PaymentStrategy)
        +checkout(amount)
    }
    PaymentStrategy <|.. CardPayment
    PaymentStrategy <|.. UpiPayment
    Checkout o-- PaymentStrategy
```

```cpp
#include <iostream>
#include <memory>
#include <string>
using namespace std;

class PaymentStrategy {
public:
    virtual bool pay(double amount) = 0;
    virtual ~PaymentStrategy() = default;
};

class CardPayment : public PaymentStrategy {
    string last4;
public:
    explicit CardPayment(string l4) : last4(move(l4)) {}
    bool pay(double a) override { cout << "Paid " << a << " by card ****" << last4 << endl; return true; }
};

class UpiPayment : public PaymentStrategy {
    string id;
public:
    explicit UpiPayment(string i) : id(move(i)) {}
    bool pay(double a) override { cout << "Paid " << a << " via UPI " << id << endl; return true; }
};

class Checkout {
    unique_ptr<PaymentStrategy> strategy;
public:
    void setStrategy(unique_ptr<PaymentStrategy> s) { strategy = move(s); }
    void checkout(double amount) {
        if (!strategy) { cout << "No payment method selected" << endl; return; }
        strategy->pay(amount);
    }
};

int main() {
    Checkout c;
    c.checkout(10);
    c.setStrategy(make_unique<CardPayment>("4242"));
    c.checkout(499.0);
    c.setStrategy(make_unique<UpiPayment>("user@bank"));   // swapped at run time
    c.checkout(120.5);
}
```

**When to use:** several variants of one algorithm, chosen by configuration or user input. **Pitfalls:** overkill for two variants that never change; clients must know which strategy to pick.

## Interview Questions

> [!question]- Strategy vs State?
> Both delegate behaviour to an object behind an interface. In Strategy, the client chooses the algorithm and strategies don't know each other. In State, the object's behaviour changes automatically as its internal state changes, and states usually trigger transitions to other states.

> [!question]- Template Method vs Strategy?
> Template Method uses inheritance: a base class fixes the algorithm's skeleton and subclasses override steps, chosen at compile time. Strategy uses composition: the whole algorithm is a separate object that can be swapped at run time.

> [!question]- How does Strategy support the Open/Closed Principle?
> New algorithms are added as new strategy classes without modifying the context or existing strategies, so the context is closed for modification but open for extension.

---
[[lld-024-observer-pattern|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-026-command-pattern|Next →]]

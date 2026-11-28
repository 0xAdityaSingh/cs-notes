---
course: Low-Level Design
module: 5
module_name: "Structural Design Patterns"
order: 16
title: "Adapter Pattern"
difficulty: Core
tags: [lld, lld-module-5]
status: todo
---
# Adapter Pattern

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 5: Structural Design Patterns</span>

> [!abstract] Concept
> The **Adapter** pattern lets two classes with **incompatible interfaces** work together. An adapter **wraps** an existing class (the *adaptee*) and exposes the interface the client expects (the *target*), translating each call. It's the software version of a travel plug adapter.

## Key Points

- Participants: **Target** (interface the client uses), **Adaptee** (existing class with the wrong interface), **Adapter** (implements Target, delegates to Adaptee).
- **Object adapter:** holds an adaptee instance (composition). Preferred, works with subclasses of the adaptee.
- **Class adapter:** inherits from both target and adaptee (multiple inheritance). Less flexible.
- Typical use: integrating a **third-party SDK** or **legacy code** you can't change.
- The adapter only converts the interface; it shouldn't add new behaviour.
- Follows the **Open/Closed Principle**: add adapters without touching client or adaptee code.

## Example

**Problem:** the app talks to a `PaymentProcessor` interface that takes rupees, but a third-party SDK only offers `makeCharge(paise)`.

```mermaid
classDiagram
    class PaymentProcessor {
        <<interface>>
        +pay(double rupees)
    }
    class StripeSdk {
        +makeCharge(long paise)
    }
    class StripeAdapter {
        -StripeSdk sdk
        +pay(double rupees)
    }
    PaymentProcessor <|.. StripeAdapter
    StripeAdapter --> StripeSdk
    Checkout --> PaymentProcessor
```

```cpp
#include <iostream>
#include <memory>

// Target: what our code expects
class PaymentProcessor {
public:
    virtual void pay(double rupees) = 0;
    virtual ~PaymentProcessor() = default;
};

// Adaptee: third-party code we can't change
class StripeSdk {
public:
    void makeCharge(long paise) { std::cout << "Stripe charged " << paise << " paise" << std::endl; }
};

// Adapter: translates pay(rupees) into makeCharge(paise)
class StripeAdapter : public PaymentProcessor {
    StripeSdk sdk;
public:
    void pay(double rupees) override { sdk.makeCharge(static_cast<long>(rupees * 100)); }
};

class Checkout {
    std::unique_ptr<PaymentProcessor> processor;
public:
    explicit Checkout(std::unique_ptr<PaymentProcessor> p) : processor(std::move(p)) {}
    void complete(double amount) { processor->pay(amount); }
};

int main() {
    Checkout checkout(std::make_unique<StripeAdapter>());
    checkout.complete(499.50);   // Stripe charged 49950 paise
}
```

**When to use:** reusing an existing class whose interface doesn't match, especially third-party or legacy code.
**Pitfalls:** a chain of adapters on adapters is a sign the interfaces should be redesigned; don't sneak business logic into the adapter.

## Interview Questions

> [!question]- What problem does the Adapter pattern solve?
> It lets a client use a class whose interface is incompatible with what the client expects, by wrapping that class in an adapter that implements the expected interface and translates calls.

> [!question]- Object adapter vs class adapter?
> An object adapter holds an instance of the adaptee and delegates to it (composition), so it works with any subclass of the adaptee. A class adapter inherits from both the target and the adaptee (multiple inheritance), which ties it to one concrete adaptee class.

> [!question]- Adapter vs Decorator vs Proxy vs Facade?
> All wrap other objects, but for different reasons. Adapter changes the interface to one the client expects. Decorator keeps the same interface and adds behaviour. Proxy keeps the same interface and controls access (lazy loading, security, caching). Facade provides a new, simpler interface over a whole subsystem of many classes.

---
[[lld-015-prototype-pattern|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-017-decorator-pattern|Next →]]

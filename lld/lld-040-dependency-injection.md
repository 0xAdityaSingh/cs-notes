---
course: Low-Level Design
module: 8
module_name: "Dependency Injection"
order: 40
title: "Dependency Injection"
difficulty: Core
tags: [lld, lld-module-8]
status: todo
---
# Dependency Injection

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 8: Dependency Injection</span>

> [!abstract] Concept
> **Dependency Injection (DI)** means a class **receives** the objects it depends on (through its constructor, a setter or a method parameter) instead of **creating** them itself. The class depends on an **interface**, and the caller (or a composition root) decides the concrete implementation. It's the practical way to apply the **Dependency Inversion Principle** and makes code easy to test with fakes.

## Key Points

- **Constructor injection** (preferred): dependencies are required and immutable after construction.
- **Setter injection:** optional or changeable dependencies; object may be half-configured.
- **Interface/method injection:** pass the dependency to the method that needs it.
- Wire everything in one place, the **composition root** (usually `main`).
- Testing: inject a fake or mock (e.g. an in-memory repository, a fake clock).
- C++ has no standard DI container; plain constructor injection with `std::unique_ptr` / references is enough for most designs.

## Example

```mermaid
classDiagram
    class Notifier {
        <<interface>>
        +send(to, msg) bool
    }
    class EmailNotifier
    class FakeNotifier
    class OrderService {
        -Notifier& notifier
        +placeOrder(user) bool
    }
    Notifier <|.. EmailNotifier
    Notifier <|.. FakeNotifier
    OrderService --> Notifier : depends on interface
```

```cpp
#include <iostream>
#include <memory>
#include <string>
#include <vector>

struct Notifier {
    virtual ~Notifier() = default;
    virtual bool send(const std::string& to, const std::string& msg) = 0;
};

struct EmailNotifier : Notifier {
    bool send(const std::string& to, const std::string& msg) override {
        std::cout << "email to " << to << ": " << msg << "\n";
        return true;
    }
};

struct FakeNotifier : Notifier {                    // used in tests
    std::vector<std::string> sent;
    bool send(const std::string& to, const std::string&) override { sent.push_back(to); return true; }
};

class OrderService {
public:
    explicit OrderService(Notifier& n) : notifier(n) {}   // constructor injection
    bool placeOrder(const std::string& user) {
        // ... persist order ...
        return notifier.send(user, "order placed");
    }
private:
    Notifier& notifier;
};

int main() {
    EmailNotifier email;                 // composition root picks the real implementation
    OrderService prod(email);
    prod.placeOrder("asha@example.com");

    FakeNotifier fake;                   // a test injects a fake
    OrderService underTest(fake);
    underTest.placeOrder("test-user");
    return fake.sent.size() == 1 ? 0 : 1;
}
```

## Interview Questions

> [!question]- What is dependency injection?
> A technique where an object's dependencies are supplied from outside (constructor, setter or method argument) rather than created inside the object, so the object depends only on abstractions.

> [!question]- Why prefer constructor injection?
> Dependencies become mandatory and visible in the signature, the object is fully initialised after construction, and fields can be immutable. Setter injection allows half-configured objects.

> [!question]- How does DI make testing easier?
> You can pass a fake or mock implementation of the interface, e.g. an in-memory repository or a notifier that records calls, so tests run fast and without real databases or networks.

---
[[lld-039-producer-consumer-problem|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-041-exception-handling-lld|Next →]]

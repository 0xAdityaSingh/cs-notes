---
course: Low-Level Design
module: 4
module_name: "Creational Design Patterns"
order: 12
title: "Factory Method"
difficulty: Core
tags: [lld, lld-module-4]
status: todo
---
# Factory Method

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 4: Creational Design Patterns</span>

> [!abstract] Concept
> **Factory Method** defines an interface for creating an object but lets **subclasses decide which concrete class to instantiate**. Client code works with the abstract **Product** and calls a **creator** method instead of `new`-ing concrete classes directly, so adding a new product type means adding a new creator, not editing existing code.

## Key Points

- Participants: **Product** (interface), **ConcreteProduct**, **Creator** (declares `createProduct()`), **ConcreteCreator** (overrides it).
- The creator usually also contains business logic that *uses* the product; only creation is deferred to subclasses.
- Supports **Open/Closed**: new product → new subclass, no edits to existing code.
- Supports **Dependency Inversion**: client depends on the Product interface, not concrete classes.
- A **simple factory** (one function with a `switch` on type) is a common, lighter relative but not the GoF pattern; it must be edited for every new type.
- Cost: one extra creator class per product type.

## Example

**Problem:** a logistics app plans deliveries but shouldn't hard-code whether it's using trucks or ships.

```mermaid
classDiagram
    class Transport {
        <<interface>>
        +deliver() string
    }
    class Truck
    class Ship
    Transport <|.. Truck
    Transport <|.. Ship
    class Logistics {
        <<abstract>>
        +createTransport()* Transport
        +planDelivery() string
    }
    class RoadLogistics
    class SeaLogistics
    Logistics <|-- RoadLogistics
    Logistics <|-- SeaLogistics
    RoadLogistics ..> Truck : creates
    SeaLogistics ..> Ship : creates
```

```cpp
#include <iostream>
#include <memory>
#include <string>

struct Transport {
    virtual ~Transport() = default;
    virtual std::string deliver() const = 0;
};
struct Truck : Transport { std::string deliver() const override { return "by road in a truck"; } };
struct Ship  : Transport { std::string deliver() const override { return "by sea in a container ship"; } };

class Logistics {
public:
    virtual ~Logistics() = default;
    virtual std::unique_ptr<Transport> createTransport() const = 0;  // the factory method
    std::string planDelivery() const {                              // logic that uses the product
        return "Delivering " + createTransport()->deliver();
    }
};
struct RoadLogistics : Logistics {
    std::unique_ptr<Transport> createTransport() const override { return std::make_unique<Truck>(); }
};
struct SeaLogistics : Logistics {
    std::unique_ptr<Transport> createTransport() const override { return std::make_unique<Ship>(); }
};

int main() {
    std::unique_ptr<Logistics> apps[] = {std::make_unique<RoadLogistics>(), std::make_unique<SeaLogistics>()};
    for (auto& app : apps) std::cout << app->planDelivery() << "\n";
}
```

**When to use:** the exact type to create varies, and you want to add types without touching the code that uses them. **Pitfalls:** a parallel hierarchy of creators can be overkill for two fixed types; a simple factory function is fine then.

## Interview Questions

> [!question]- What problem does the Factory Method pattern solve?
> It removes direct dependencies on concrete classes from client code: the client asks a creator for a Product, and subclasses of the creator decide which concrete product to build. New product types are added by adding new creators, without modifying existing code.

> [!question]- Factory Method vs simple factory?
> A simple factory is one function or class with a conditional that returns different types; adding a type means editing it. Factory Method uses inheritance: each concrete creator overrides the creation method, so adding a type means adding a subclass (Open/Closed).

> [!question]- Factory Method vs Abstract Factory?
> Factory Method creates one product through a method overridden by subclasses. Abstract Factory is an object with several factory methods that create a whole family of related products that must be used together.

---
[[lld-011-singleton-design-pattern|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-013-builder-pattern|Next →]]

---
course: Low-Level Design
module: 5
module_name: "Structural Design Patterns"
order: 17
title: "Decorator Pattern"
difficulty: Core
tags: [lld, lld-module-5]
status: todo
---
# Decorator Pattern

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 5: Structural Design Patterns</span>

> [!abstract] Concept
> The **Decorator** pattern adds **responsibilities to an object at run time** by wrapping it in decorator objects that share the same interface. Decorators can be **stacked**, each adding a bit of behaviour before or after delegating to the wrapped object, which avoids an explosion of subclasses.

## Key Points

- Participants: **Component** (interface), **ConcreteComponent** (base object), **Decorator** (implements Component and holds a Component), **ConcreteDecorators**.
- Same interface in and out, so clients can't tell a decorated object from a plain one.
- Combine features freely: `Milk(Sugar(Espresso))` instead of `EspressoWithMilkAndSugar` subclasses.
- Favours **composition over inheritance**; follows the Open/Closed Principle.
- Real examples: Java I/O streams (`BufferedInputStream(FileInputStream)`), middleware chains, logging/caching wrappers.
- Order of wrapping can matter (e.g. compress then encrypt vs encrypt then compress).

## Example

**Problem:** a coffee shop has many add-ons; making a subclass for every combination doesn't scale.

```mermaid
classDiagram
    class Beverage {
        <<interface>>
        +cost() double
        +description() string
    }
    class Espresso
    class AddOn {
        <<abstract>>
        #Beverage inner
    }
    class Milk
    class Sugar
    Beverage <|.. Espresso
    Beverage <|.. AddOn
    AddOn <|-- Milk
    AddOn <|-- Sugar
    AddOn o--> Beverage : wraps
```

```cpp
#include <iostream>
#include <memory>
#include <string>

class Beverage {
public:
    virtual double cost() const = 0;
    virtual std::string description() const = 0;
    virtual ~Beverage() = default;
};

class Espresso : public Beverage {
public:
    double cost() const override { return 100; }
    std::string description() const override { return "Espresso"; }
};

// Base decorator: same interface, holds the wrapped beverage
class AddOn : public Beverage {
protected:
    std::unique_ptr<Beverage> inner;
public:
    explicit AddOn(std::unique_ptr<Beverage> b) : inner(std::move(b)) {}
};

class Milk : public AddOn {
public:
    using AddOn::AddOn;
    double cost() const override { return inner->cost() + 30; }
    std::string description() const override { return inner->description() + " + Milk"; }
};

class Sugar : public AddOn {
public:
    using AddOn::AddOn;
    double cost() const override { return inner->cost() + 10; }
    std::string description() const override { return inner->description() + " + Sugar"; }
};

int main() {
    std::unique_ptr<Beverage> order =
        std::make_unique<Sugar>(std::make_unique<Milk>(std::make_unique<Espresso>()));
    std::cout << order->description() << " = Rs " << order->cost() << std::endl;
    // Espresso + Milk + Sugar = Rs 140
}
```

**When to use:** adding optional, combinable behaviour to individual objects without changing their class.
**Pitfalls:** many tiny wrapper objects make debugging harder; code that checks the concrete type breaks once an object is wrapped.

## Interview Questions

> [!question]- Why use Decorator instead of subclassing?
> Subclassing fixes behaviour at compile time and needs a class for every combination of features. Decorators add behaviour at run time and can be combined freely, so n features need n decorators instead of 2^n subclasses.

> [!question]- How does a decorator differ from an adapter?
> A decorator keeps the same interface as the object it wraps and adds behaviour. An adapter changes the interface to a different one the client expects, without adding behaviour.

> [!question]- Decorator vs Proxy, since both wrap an object with the same interface?
> Intent differs. A decorator adds responsibilities and is usually stacked and composed by the client. A proxy controls access to the real object (lazy creation, permissions, remote calls, caching) and usually manages the real object's lifecycle itself.

---
[[lld-016-adapter-pattern|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-018-facade-pattern|Next →]]

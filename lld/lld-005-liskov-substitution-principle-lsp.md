---
course: Low-Level Design
module: 2
module_name: "Solid Principles"
order: 5
title: "Liskov Substitution Principle (LSP)"
difficulty: Core
tags: [lld, lld-module-2]
status: todo
---
# Liskov Substitution Principle (LSP)

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 2: Solid Principles</span>

> [!abstract] Concept
> The **Liskov Substitution Principle (LSP)** says objects of a subclass must be usable **anywhere the base class is expected without breaking correctness**. A subclass must honour the base class's **contract**: it can't strengthen preconditions, weaken postconditions, or throw on operations the base promises to support.

## Key Points

- "Is-a" in the real world doesn't guarantee is-a in code (the square/rectangle and penguin/bird problems).
- Violation symptoms: overridden methods that throw `not supported`, `instanceof`/`dynamic_cast` checks in callers, surprising side effects.
- Rules: same or weaker preconditions, same or stronger postconditions, preserve invariants.
- Fix: rethink the hierarchy, split interfaces (ISP), or use composition.
- LSP is what makes polymorphism safe; without it, OCP breaks down.

## Example

**Violates LSP:** `Penguin` is a `Bird`, but it can't honour `fly()`. Code written against `Bird` breaks.

```cpp
#include <stdexcept>

class Bird {
public:
    virtual ~Bird() = default;
    virtual void fly() { /* flap wings */ }
};

class Penguin : public Bird {
public:
    void fly() override { throw std::logic_error("penguins can't fly"); }  // breaks the contract
};
```

**Follows LSP:** only birds that can fly promise to fly.

```cpp
#include <iostream>
#include <memory>
#include <vector>

class Bird {
public:
    virtual ~Bird() = default;
    virtual void eat() const { std::cout << "eating\n"; }
};

class FlyingBird : public Bird {
public:
    virtual void fly() const = 0;
};

class Sparrow : public FlyingBird {
public:
    void fly() const override { std::cout << "sparrow flies\n"; }
};

class Penguin : public Bird {
public:
    void swim() const { std::cout << "penguin swims\n"; }
};

void migrate(const std::vector<std::shared_ptr<FlyingBird>>& flock) {
    for (const auto& b : flock) b->fly();   // safe for every FlyingBird
}

int main() {
    migrate({std::make_shared<Sparrow>()});
    Penguin().swim();
}
```

```mermaid
classDiagram
    class Bird {
        +eat()
    }
    class FlyingBird {
        <<abstract>>
        +fly()
    }
    class Sparrow {
        +fly()
    }
    class Penguin {
        +swim()
    }
    Bird <|-- FlyingBird
    FlyingBird <|-- Sparrow
    Bird <|-- Penguin
```

## Interview Questions

> [!question]- State the Liskov Substitution Principle.
> If S is a subtype of T, objects of type T may be replaced with objects of type S without altering the correctness of the program.

> [!question]- Why does a Square inheriting from Rectangle violate LSP?
> Rectangle lets width and height be set independently. A Square must keep them equal, so setting the width also changes the height, breaking callers who expect `setWidth(5); setHeight(4); area() == 20`.

> [!question]- What are signs of an LSP violation?
> Subclasses that throw for inherited methods, empty or no-op overrides of required behaviour, and client code that type-checks (`dynamic_cast`) to handle special subclasses.

---
[[lld-004-open-closed-principle-ocp|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-006-interface-segregation-principle-isp|Next →]]

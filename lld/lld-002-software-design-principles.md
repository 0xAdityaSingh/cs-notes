---
course: Low-Level Design
module: 1
module_name: "Introduction to LLD"
order: 2
title: "Software Design Principles"
difficulty: Core
tags: [lld, lld-module-1]
status: todo
---
# Software Design Principles

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 1: Introduction to LLD</span>

> [!abstract] Concept
> **Software design principles** are rules of thumb that keep code simple and easy to change. The classics are **DRY** (don't repeat yourself), **KISS** (keep it simple), **YAGNI** (you aren't gonna need it), **separation of concerns**, **high cohesion / low coupling**, **composition over inheritance**, **encapsulation**, and the **Law of Demeter**. SOLID (next topics) builds on these.

## Key Points

- **DRY:** every piece of knowledge has one authoritative place; duplication means fixes get applied in one copy and missed in another.
- **KISS:** the simplest design that meets the requirements wins; complexity is a cost.
- **YAGNI:** don't build features or abstractions for imagined future needs.
- **High cohesion, low coupling:** a class does one related set of things, and depends on as few other classes as possible.
- **Composition over inheritance:** build behaviour by combining objects (has-a) instead of deep is-a hierarchies.
- **Encapsulation:** hide internal state; expose behaviour through a small interface.
- **Law of Demeter:** talk only to your direct collaborators (`a.getB().getC().doX()` is a smell).

## Example

**Composition over inheritance.** Inheriting to reuse behaviour leads to a class explosion (`FlyingRobotDog`, `SwimmingRobotDog`…). Composing behaviours keeps it flexible:

```cpp
#include <iostream>
#include <memory>

struct MoveBehaviour {
    virtual ~MoveBehaviour() = default;
    virtual void move() const = 0;
};
struct Walk : MoveBehaviour { void move() const override { std::cout << "walks\n"; } };
struct Fly  : MoveBehaviour { void move() const override { std::cout << "flies\n"; } };

class Robot {
public:
    explicit Robot(std::unique_ptr<MoveBehaviour> m) : move_(std::move(m)) {}
    void setMove(std::unique_ptr<MoveBehaviour> m) { move_ = std::move(m); }  // change at runtime
    void act() const { move_->move(); }
private:
    std::unique_ptr<MoveBehaviour> move_;   // has-a, not is-a
};

int main() {
    Robot r(std::make_unique<Walk>());
    r.act();                              // walks
    r.setMove(std::make_unique<Fly>());
    r.act();                              // flies
}
```

```mermaid
classDiagram
    class MoveBehaviour {
        <<interface>>
        +move()
    }
    class Walk
    class Fly
    class Robot {
        -move_: unique_ptr~MoveBehaviour~
        +act()
        +setMove(m)
    }
    MoveBehaviour <|.. Walk
    MoveBehaviour <|.. Fly
    Robot *-- MoveBehaviour
```

## Interview Questions

> [!question]- Explain DRY, KISS and YAGNI.
> DRY: each piece of knowledge or logic should live in exactly one place. KISS: prefer the simplest solution that works. YAGNI: don't implement functionality or abstractions until they're actually needed.

> [!question]- Why prefer composition over inheritance?
> Inheritance couples subclasses tightly to the parent's implementation and fixes behaviour at compile time; deep hierarchies become fragile. Composition lets you mix and swap behaviours at runtime and keeps classes small and independent.

> [!question]- What is meant by high cohesion and low coupling?
> High cohesion: a module's members all serve one focused purpose. Low coupling: modules depend on each other as little as possible, ideally through stable interfaces, so changing one doesn't ripple into others.

---
[[lld-001-introduction-to-low-level-design|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-003-single-responsibility-principle-srp|Next →]]

---
course: Low-Level Design
module: 5
module_name: "Structural Design Patterns"
order: 18
title: "Facade Pattern"
difficulty: Core
tags: [lld, lld-module-5]
status: todo
---
# Facade Pattern

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 5: Structural Design Patterns</span>

> [!abstract] Concept
> The **Facade** pattern provides **one simple, unified interface** to a complex subsystem made of many classes. Clients call the facade instead of coordinating the subsystem's parts themselves, which reduces coupling and hides complexity.

## Key Points

- Participants: **Facade** (simple entry point) and the **subsystem classes** it coordinates.
- The facade doesn't hide the subsystem completely: advanced clients can still use the parts directly.
- Reduces the number of objects clients depend on (**Law of Demeter**, loose coupling).
- Often a single high-level method runs a whole workflow in the right order.
- Real examples: an `OrderService.placeOrder()` hiding inventory, payment and shipping; library wrappers like `requests` over raw HTTP.
- Risk: a facade that grows to do everything becomes a **god object**.

## Example

**Problem:** watching a movie means turning on the projector, the amplifier and dimming lights in the right order every time.

```mermaid
classDiagram
    class HomeTheaterFacade {
        +watchMovie(string title)
        +endMovie()
    }
    class Projector {
        +on()
        +off()
    }
    class Amplifier {
        +on()
        +setVolume(int level)
        +off()
    }
    class Lights {
        +dim(int percent)
        +on()
    }
    HomeTheaterFacade --> Projector
    HomeTheaterFacade --> Amplifier
    HomeTheaterFacade --> Lights
    Client --> HomeTheaterFacade
```

```cpp
#include <iostream>
#include <string>

class Projector {
public:
    void on() { std::cout << "Projector on" << std::endl; }
    void off() { std::cout << "Projector off" << std::endl; }
};

class Amplifier {
public:
    void on() { std::cout << "Amplifier on" << std::endl; }
    void setVolume(int level) { std::cout << "Volume " << level << std::endl; }
    void off() { std::cout << "Amplifier off" << std::endl; }
};

class Lights {
public:
    void dim(int percent) { std::cout << "Lights dimmed to " << percent << "%" << std::endl; }
    void on() { std::cout << "Lights on" << std::endl; }
};

// Facade: one call runs the whole workflow in the right order
class HomeTheaterFacade {
    Projector projector;
    Amplifier amp;
    Lights lights;
public:
    void watchMovie(const std::string& title) {
        lights.dim(10);
        projector.on();
        amp.on();
        amp.setVolume(6);
        std::cout << "Playing " << title << std::endl;
    }
    void endMovie() {
        amp.off();
        projector.off();
        lights.on();
    }
};

int main() {
    HomeTheaterFacade theater;
    theater.watchMovie("Inception");
    theater.endMovie();
}
```

**When to use:** giving clients a simple entry point to a complicated subsystem, or layering a system (each layer talks to the next through a facade).
**Pitfalls:** don't let the facade absorb business logic from every part of the system; keep it a thin coordinator.

## Interview Questions

> [!question]- What is the Facade pattern?
> A structural pattern that provides a single simplified interface to a set of classes in a subsystem, so clients don't need to know how those classes interact.

> [!question]- Facade vs Adapter?
> An adapter makes one existing interface match another interface the client expects. A facade defines a new, simpler interface over many classes to make a subsystem easier to use. Adapter is about compatibility; facade is about simplicity.

> [!question]- Does a facade prevent access to the subsystem?
> No. It's a convenience layer; clients that need fine-grained control can still use the subsystem classes directly. If access must be restricted, that's closer to a proxy or to module visibility rules.

---
[[lld-017-decorator-pattern|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-019-composite-pattern|Next →]]

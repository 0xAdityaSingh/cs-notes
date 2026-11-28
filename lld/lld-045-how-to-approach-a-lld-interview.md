---
course: Low-Level Design
module: 10
module_name: "Best practices in LLD"
order: 45
title: "How to approach a LLD Interview"
difficulty: Core
tags: [lld, lld-module-10]
status: todo
---
# How to approach a LLD Interview

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 10: Best practices in LLD</span>

> [!abstract] Concept
> LLD interviews (typically 45–60 minutes) test whether you can turn a vague problem into **clean, extensible classes** and **working code**. Interviewers care more about structured thinking, clear entities and responsibilities, sensible patterns and handling concurrency/edge cases than about finishing every feature. Follow a repeatable framework and talk through it.

## Key Points

- **1. Clarify requirements (5 min):** functional scope, actors, scale, what's out of scope. Write them down.
- **2. Identify entities (5 min):** nouns → classes, verbs → methods; find enums and value objects.
- **3. Relationships and class diagram (10 min):** has-a vs is-a, multiplicities, interfaces.
- **4. Apply principles/patterns:** SOLID; Strategy for swappable algorithms, State for lifecycles, Observer for notifications, Factory/Singleton where justified.
- **5. Write core code (15–20 min):** the main flow end to end first, then extra features.
- **6. Concurrency and edge cases:** which methods are concurrent, what's locked, invalid input, failure paths.
- **7. Discuss extensions:** how new requirements fit without rewriting (Open/Closed).

## Example

```mermaid
flowchart TD
    A[Clarify requirements and scope] --> B[Identify entities, enums, actors]
    B --> C[Define relationships and class diagram]
    C --> D[Pick patterns and apply SOLID]
    D --> E[Code the core flow end to end]
    E --> F[Handle concurrency and edge cases]
    F --> G[Discuss extensions and trade-offs]
    G -.->|new requirement| C
```

| Common problem | Patterns that usually fit |
|---|---|
| Parking lot | Strategy (slot allocation, pricing), Factory (vehicles), Singleton (lot) |
| Vending machine / ATM | State (machine states), Chain of Responsibility (cash dispensing) |
| Logging framework | Chain of Responsibility (levels), Observer/Strategy (appenders), Singleton |
| Elevator | State, Strategy (scheduling), Observer (displays) |
| Pub-sub / notification | Observer, producer-consumer queues |

## Interview Questions

> [!question]- What should you do in the first five minutes of an LLD interview?
> Clarify requirements: ask about actors, core use cases, constraints and what's out of scope, and write a short list the interviewer agrees with. It prevents designing the wrong system.

> [!question]- How do you identify classes from requirements?
> Pick out nouns (vehicle, slot, ticket) as candidate classes and verbs (park, pay, exit) as methods; group fixed sets of values as enums; then assign each responsibility to the class that owns the data.

> [!question]- How do you show extensibility in your design?
> Program to interfaces, use patterns like Strategy and Factory at points likely to change, and walk through how a new requirement (a new vehicle type, a new pricing rule) is added by writing a new class rather than editing existing ones.

---
[[lld-044-database-design-and-integration|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-046-parking-lot-design|Next →]]

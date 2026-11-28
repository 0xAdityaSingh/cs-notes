---
course: Low-Level Design
module: 3
module_name: "UML"
order: 8
title: "Unified Modeling Language (UML)"
difficulty: Basic
tags: [lld, lld-module-3]
status: todo
---
# Unified Modeling Language (UML)

<span class="badge basic">Basic</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 3: UML</span>

> [!abstract] Concept
> The **Unified Modeling Language (UML)** is a standard visual language for describing software designs. It defines **structural diagrams** (what the system is made of) and **behavioural diagrams** (what it does over time). In LLD interviews, the **class diagram** and the **sequence diagram** are by far the most used.

## Key Points

- **Structural:** class, object, component, package, deployment, composite structure diagrams.
- **Behavioural:** use case, activity, state machine diagrams.
- **Interaction (behavioural):** sequence, communication, timing, interaction overview diagrams.
- **Use case diagram:** actors and what they can do (requirements view).
- **Sequence diagram:** messages between objects over time for one scenario.
- **State diagram:** states of one object and the events that move it between them (e.g. order lifecycle).
- UML is a communication tool: sketch what clarifies the design; don't diagram everything.

## Example

**Sequence diagram:** a user withdrawing cash from an ATM.

```mermaid
sequenceDiagram
    actor User
    participant ATM
    participant Bank
    User->>ATM: insert card, enter PIN
    ATM->>Bank: verifyPin(card, pin)
    Bank-->>ATM: ok
    User->>ATM: withdraw(500)
    ATM->>Bank: debit(account, 500)
    Bank-->>ATM: success
    ATM-->>User: dispense cash
```

**State diagram:** the lifecycle of an order.

```mermaid
stateDiagram-v2
    [*] --> Created
    Created --> Paid: payment success
    Created --> Cancelled: cancel
    Paid --> Shipped: dispatch
    Shipped --> Delivered: delivery confirmed
    Paid --> Refunded: cancel after payment
    Delivered --> [*]
    Cancelled --> [*]
    Refunded --> [*]
```

## Interview Questions

> [!question]- What are the two main categories of UML diagrams?
> Structural diagrams (class, object, component, package, deployment) that show the static structure, and behavioural diagrams (use case, activity, state machine, and interaction diagrams like sequence) that show dynamic behaviour.

> [!question]- When would you use a sequence diagram vs a class diagram?
> A class diagram shows the static structure: classes, attributes, methods and relationships. A sequence diagram shows how objects interact over time for a specific scenario, in the order messages are sent.

> [!question]- What is a use case diagram for?
> Capturing functional requirements: the actors (users or external systems) and the use cases (goals) they can perform, along with relationships like include and extend.

---
[[lld-007-dependency-inversion-principle-dip|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-009-class-uml-diagrams|Next →]]

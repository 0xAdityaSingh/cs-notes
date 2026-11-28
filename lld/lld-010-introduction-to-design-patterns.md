---
course: Low-Level Design
module: 4
module_name: "Creational Design Patterns"
order: 10
title: "Introduction to Design Patterns"
difficulty: Basic
tags: [lld, lld-module-4]
status: todo
---
# Introduction to Design Patterns

<span class="badge basic">Basic</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 4: Creational Design Patterns</span>

> [!abstract] Concept
> A **design pattern** is a reusable, named solution to a problem that keeps coming up in object-oriented design. It isn't finished code you paste in: it's a **template** for arranging classes and objects, described by its intent, participants and trade-offs. The classic catalogue is the **Gang of Four (GoF)** book (1994), which groups 23 patterns into **creational**, **structural** and **behavioural** families.

## Key Points

- Patterns give teams a **shared vocabulary**: "use a Strategy here" says a lot in three words.
- **Creational** patterns control *how objects are created*; **structural** patterns control *how classes and objects are composed*; **behavioural** patterns control *how objects communicate and share responsibility*.
- Each pattern has: **intent**, **problem**, **solution (participants)**, **consequences**.
- Most patterns lean on two principles: **program to an interface, not an implementation**, and **favour composition over inheritance**.
- Patterns support SOLID: Strategy and Decorator → Open/Closed; Factory and DI → Dependency Inversion.
- Over-using patterns is an anti-pattern: add one when the problem it solves actually exists.

## Example

| Family | Question it answers | Patterns |
|---|---|---|
| **Creational** | How are objects created? | Singleton, Factory Method, Abstract Factory, Builder, Prototype |
| **Structural** | How are classes and objects combined? | Adapter, Decorator, Facade, Composite, Proxy, Bridge, Flyweight |
| **Behavioural** | How do objects talk and divide work? | Iterator, Observer, Strategy, Command, Template Method, State, Chain of Responsibility, Visitor, Mediator, Memento (+ Interpreter) |

```mermaid
flowchart TD
    P[Design patterns] --> C[Creational]
    P --> S[Structural]
    P --> B[Behavioural]
    C --> C1["Singleton, Factory Method, Abstract Factory, Builder, Prototype"]
    S --> S1["Adapter, Decorator, Facade, Composite, Proxy, Bridge, Flyweight"]
    B --> B1["Observer, Strategy, Command, State, Iterator, Template Method, ..."]
```

**How to pick one in an interview:** first name the *change* you expect (new types? new behaviours? new steps?), then pick the pattern that isolates that change behind an interface.

## Interview Questions

> [!question]- What is a design pattern?
> A general, reusable solution to a commonly occurring problem in software design. It describes how to structure classes and objects to solve that problem, not a specific piece of code.

> [!question]- What are the three categories of GoF design patterns?
> Creational (object creation: Singleton, Factory Method, Abstract Factory, Builder, Prototype), structural (composition of classes and objects: Adapter, Decorator, Facade, Composite, Proxy, Bridge, Flyweight) and behavioural (communication and responsibility: Observer, Strategy, Command, State, Iterator, and others).

> [!question]- Can design patterns be harmful?
> Yes. Applying a pattern where its problem doesn't exist adds indirection and classes with no benefit. Use a pattern when it removes real duplication or isolates a change you actually expect.

---
[[lld-009-class-uml-diagrams|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-011-singleton-design-pattern|Next →]]

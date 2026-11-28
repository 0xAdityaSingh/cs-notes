---
course: OOPs
kind: lesson
module: 1
module_name: "Introduction to OOPS"
order: 2
title: "What is OOPS"
difficulty: Basic
tags: [oops, oops-module-1]
status: todo
---
# What is OOPS

<span class="badge basic">Basic</span> <span class="badge topic">OOPs</span> <span class="badge topic">Module 1: Introduction to OOPS</span>

> [!abstract] Concept
> **Object-Oriented Programming (OOP)** organises a program around **objects**: bundles of **data** (state) and the **behaviour** (methods) that works on that data. Instead of a long list of functions passing data around (procedural style), you model the problem as interacting objects, like `Account`, `Customer` and `Bank`.
>
> OOP rests on four pillars: **encapsulation**, **abstraction**, **inheritance** and **polymorphism**.

## Key Points

- **Class:** a blueprint describing state and behaviour. **Object:** a concrete instance of a class.
- **Encapsulation:** keep data private and expose controlled methods.
- **Abstraction:** show what an object does, hide how it does it.
- **Inheritance:** a class reuses and extends another class (is-a relationship).
- **Polymorphism:** one interface, many implementations; the call resolves to the right behaviour at runtime.
- Benefits: modularity, reuse, easier maintenance, and code that mirrors the real-world domain.
- Java is almost purely OO (everything is in a class); C++ is multi-paradigm (free functions, procedural and OO all allowed).

## Example

Procedural vs object-oriented thinking for a bank account.

**Java**
```java
public class Main {
    static class Account {
        private int balance;               // state is hidden

        void deposit(int amount) {          // behaviour lives with the data
            if (amount > 0) balance += amount;
        }

        int getBalance() { return balance; }
    }

    public static void main(String[] args) {
        Account acc = new Account();
        acc.deposit(500);
        acc.deposit(-20);                  // rejected by the object itself
        System.out.println("Balance: " + acc.getBalance());
    }
}
```

**C++**
```cpp
#include <iostream>

class Account {
    int balance = 0;                   // private by default in a class
public:
    void deposit(int amount) {
        if (amount > 0) balance += amount;
    }
    int getBalance() const { return balance; }
};

int main() {
    Account acc;                       // object on the stack, no `new` needed
    acc.deposit(500);
    acc.deposit(-20);
    std::cout << "Balance: " << acc.getBalance() << std::endl;
}
```

```mermaid
flowchart TB
    OOP((OOP)) --> E[Encapsulation]
    OOP --> A[Abstraction]
    OOP --> I[Inheritance]
    OOP --> P[Polymorphism]
```

## Interview Questions

> [!question]- What are the four pillars of OOP?
> Encapsulation (bundle data with methods and hide internals), abstraction (expose only essential behaviour), inheritance (derive new classes from existing ones) and polymorphism (one interface, multiple behaviours resolved at runtime or compile time).

> [!question]- How is OOP different from procedural programming?
> Procedural code organises a program as functions operating on shared data. OOP bundles data and the functions that use it into objects, protecting the data and modelling the problem as interacting entities.

> [!question]- Is C++ a pure object-oriented language? Is Java?
> Neither is 100% pure. C++ is multi-paradigm: you can write free functions and procedural code. Java is closer, since all code lives in classes, but it still has primitive types like int that aren't objects.

---
[[oops-001-java-basics|← Prev]] · [[00-oops-index|OOPs]] · [[oops-003-classes-and-objects|Next →]]

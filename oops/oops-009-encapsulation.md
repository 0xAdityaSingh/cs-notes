---
course: OOPs
kind: lesson
module: 2
module_name: "Core Principles of OOPS"
order: 9
title: "Encapsulation"
difficulty: Core
tags: [oops, oops-module-2]
status: todo
---
# Encapsulation

<span class="badge core">Core</span> <span class="badge topic">OOPs</span> <span class="badge topic">Module 2: Core Principles of OOPS</span>

> [!abstract] Concept
> **Encapsulation** bundles an object's **data** and the **methods** that work on it into one unit, and **hides the internal state** behind a controlled interface. Fields are kept `private`; outside code goes through methods that can **validate** changes and keep the object in a consistent state (its **invariants**).

## Key Points

- Make fields `private`; expose behaviour, not raw data.
- Getters/setters are not automatically encapsulation: a setter that accepts anything just makes the field public with extra steps. Validate inside.
- Protects **invariants** (e.g. balance never negative) in one place.
- Lets you change the internal representation without breaking callers.
- Immutable objects (`final` fields in Java, `const` members in C++) are the strongest form.
- Java and C++ both use `private`; C++ also has `friend`, which deliberately punches a hole in encapsulation.

## Example

A bank account whose balance can only change through validated operations.

```mermaid
classDiagram
    class BankAccount {
        -String owner
        -double balance
        +deposit(double amount)
        +withdraw(double amount) bool
        +getBalance() double
    }
```

**Java**
```java
public class Main {
    static class BankAccount {
        private final String owner;
        private double balance;          // hidden: only changed through methods

        BankAccount(String owner) { this.owner = owner; }

        void deposit(double amount) {
            if (amount <= 0) throw new IllegalArgumentException("amount must be positive");
            balance += amount;
        }

        boolean withdraw(double amount) {
            if (amount <= 0 || amount > balance) return false;   // invariant: balance >= 0
            balance -= amount;
            return true;
        }

        double getBalance() { return balance; }
    }

    public static void main(String[] args) {
        BankAccount acc = new BankAccount("Asha");
        acc.deposit(100);
        System.out.println(acc.withdraw(30));   // true
        System.out.println(acc.withdraw(500));  // false
        System.out.println(acc.getBalance());   // 70.0
    }
}
```

**C++**
```cpp
#include <iostream>
#include <stdexcept>
#include <string>

class BankAccount {
    std::string owner;
    double balance = 0;                  // private by default in a class
public:
    explicit BankAccount(std::string o) : owner(std::move(o)) {}

    void deposit(double amount) {
        if (amount <= 0) throw std::invalid_argument("amount must be positive");
        balance += amount;
    }

    bool withdraw(double amount) {
        if (amount <= 0 || amount > balance) return false;   // invariant: balance >= 0
        balance -= amount;
        return true;
    }

    double getBalance() const { return balance; }
};

int main() {
    BankAccount acc("Asha");
    acc.deposit(100);
    std::cout << std::boolalpha << acc.withdraw(30) << "\n";   // true
    std::cout << acc.withdraw(500) << "\n";                     // false
    std::cout << acc.getBalance() << "\n";                      // 70
}
```

## Interview Questions

> [!question]- What is encapsulation?
> Bundling data with the methods that operate on it and restricting direct access to the data, so the object controls how its state changes and can enforce its invariants.

> [!question]- Is a class with private fields and public getters/setters for every field encapsulated?
> Only nominally. If the setters accept any value, outside code can still put the object in an invalid state. Real encapsulation exposes meaningful operations (deposit, withdraw) that validate input.

> [!question]- Encapsulation vs abstraction?
> Encapsulation hides an object's internal state and implementation details behind its interface. Abstraction exposes only the essential behaviour of a concept and hides complexity. Encapsulation is one of the mechanisms used to achieve abstraction.

---
[[oops-008-practice-constructors|← Prev]] · [[00-oops-index|OOPs]] · [[oops-010-practice-encapsulation|Next →]]

---
course: Low-Level Design
module: 2
module_name: "Solid Principles"
order: 3
title: "Single Responsibility Principle (SRP)"
difficulty: Core
tags: [lld, lld-module-2]
status: todo
---
# Single Responsibility Principle (SRP)

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 2: Solid Principles</span>

> [!abstract] Concept
> The **Single Responsibility Principle (SRP)** says a class should have **one reason to change**: it should be responsible to one actor or one concern. When a class mixes business logic, persistence, formatting and notifications, a change to any of them risks breaking the others.

## Key Points

- "Responsibility" = a reason to change (e.g. the report format, the storage engine, the tax rules).
- Symptoms of violation: huge classes, many unrelated imports, methods that don't use each other's fields, frequent merge conflicts.
- Fix: split into smaller classes, each owning one concern, and compose them.
- SRP increases cohesion and makes unit testing easier (test each concern alone).
- Don't over-split: two things that always change together can live together.
- Applies to functions and modules too, not only classes.

## Example

**Violates SRP:** `Invoice` calculates totals, prints itself and saves itself to a file. Three reasons to change.

```cpp
#include <fstream>
#include <iostream>
#include <string>

class Invoice {
public:
    explicit Invoice(double amount) : amount_(amount) {}
    double total() const { return amount_ * 1.18; }                    // business rule
    void print() const { std::cout << "Total: " << total() << "\n"; }  // presentation
    void save(const std::string& path) const {                         // persistence
        std::ofstream(path) << total();
    }
private:
    double amount_;
};
```

**Follows SRP:** each class has one job.

```cpp
#include <fstream>
#include <iostream>
#include <string>

class Invoice {                          // business rules only
public:
    explicit Invoice(double amount) : amount_(amount) {}
    double total() const { return amount_ * 1.18; }
private:
    double amount_;
};

class InvoicePrinter {                   // presentation only
public:
    void print(const Invoice& inv) const { std::cout << "Total: " << inv.total() << "\n"; }
};

class InvoiceRepository {                // persistence only
public:
    void save(const Invoice& inv, const std::string& path) const { std::ofstream(path) << inv.total(); }
};

int main() {
    Invoice inv(100);
    InvoicePrinter().print(inv);         // Total: 118
}
```

```mermaid
classDiagram
    class Invoice {
        -amount: double
        +total() double
    }
    class InvoicePrinter {
        +print(inv)
    }
    class InvoiceRepository {
        +save(inv, path)
    }
    InvoicePrinter ..> Invoice : uses
    InvoiceRepository ..> Invoice : uses
```

## Interview Questions

> [!question]- What is the Single Responsibility Principle?
> A class should have only one reason to change, meaning it serves one concern or one actor. Unrelated responsibilities belong in separate classes.

> [!question]- How do you spot an SRP violation?
> The class is large, has methods touching unrelated state, imports many unrelated libraries (DB, UI, network), or changes for multiple unrelated reasons (formatting change, storage change, rule change).

> [!question]- Can SRP be taken too far?
> Yes. Splitting code that always changes together into many tiny classes adds indirection without benefit. Group by reason to change, not by number of methods.

---
[[lld-002-software-design-principles|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-004-open-closed-principle-ocp|Next →]]

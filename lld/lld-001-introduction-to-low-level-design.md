---
course: Low-Level Design
module: 1
module_name: "Introduction to LLD"
order: 1
title: "Introduction to Low Level Design"
difficulty: Basic
tags: [lld, lld-module-1]
status: todo
---
# Introduction to Low Level Design

<span class="badge basic">Basic</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 1: Introduction to LLD</span>

> [!abstract] Concept
> **Low-Level Design (LLD)** is the step where a feature or system is turned into concrete **classes, interfaces, methods, relationships and data structures**. High-Level Design (HLD) decides *which services and components exist* and how they talk; LLD decides *how each component is built inside*: what objects exist, what each one is responsible for, and how they collaborate.

## Key Points

- **HLD vs LLD:** HLD = architecture (services, databases, queues, scaling). LLD = object model (classes, interfaces, methods, patterns).
- Goals of good LLD: **readable**, **extensible** (new features without rewrites), **testable**, **maintainable**, correct under **concurrency**.
- Core tools: OOP (encapsulation, abstraction, inheritance, polymorphism), **SOLID**, **design patterns**, **UML** diagrams.
- Typical LLD output: requirements → entities → class diagram → key flows (sequence diagrams) → code.
- In interviews (machine-coding rounds), you're judged on modelling, naming, separation of concerns and handling edge cases, not on clever algorithms.
- Favour **composition**, small focused classes, and programming to **interfaces**.

## Example

A tiny LLD for a **library**: identify the entities and how they relate.

```mermaid
classDiagram
    class Library {
        -books: vector~Book~
        -members: vector~Member~
        +issueBook(memberId, isbn) Loan
    }
    class Book {
        -isbn: string
        -title: string
        +isAvailable() bool
    }
    class Member {
        -id: int
        -name: string
    }
    class Loan {
        -dueDate: Date
        +isOverdue() bool
    }
    Library "1" o-- "*" Book : holds
    Library "1" o-- "*" Member : registers
    Member "1" --> "*" Loan : has
    Loan --> Book : for
```

```cpp
#include <iostream>
#include <string>
#include <vector>

class Book {
public:
    Book(std::string isbn, std::string title) : isbn_(std::move(isbn)), title_(std::move(title)) {}
    const std::string& isbn() const { return isbn_; }
    bool isAvailable() const { return available_; }
    void setAvailable(bool a) { available_ = a; }
private:
    std::string isbn_, title_;
    bool available_ = true;
};

class Library {
public:
    void addBook(Book b) { books_.push_back(std::move(b)); }
    bool issue(const std::string& isbn) {
        for (auto& b : books_)
            if (b.isbn() == isbn && b.isAvailable()) { b.setAvailable(false); return true; }
        return false;
    }
private:
    std::vector<Book> books_;
};

int main() {
    Library lib;
    lib.addBook(Book("978-1", "Clean Code"));
    std::cout << lib.issue("978-1") << " " << lib.issue("978-1") << "\n";  // 1 0
}
```

## Interview Questions

> [!question]- What is the difference between HLD and LLD?
> HLD describes the overall architecture: services, data stores, communication and scaling. LLD describes the internals of a component: classes, interfaces, methods, relationships and design patterns, close to actual code.

> [!question]- What does an interviewer look for in an LLD round?
> Clear requirements, sensible entities and responsibilities, clean interfaces, use of SOLID and patterns where they fit (not forced), extensibility, handling of edge cases and concurrency, and readable working code.

> [!question]- How do you start an LLD problem?
> Clarify functional requirements and scope, list the core entities (nouns) and actions (verbs), define relationships and a class diagram, walk through key use cases, then write code for the core flows.

---
[[00-lld-index|Low-Level Design]] · [[lld-002-software-design-principles|Next →]]

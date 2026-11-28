---
course: OOPs
kind: lesson
module: 6
module_name: "OOP Design and Lifecycle Management"
order: 32
title: "Design Principles"
difficulty: Core
tags: [oops, oops-module-6]
status: todo
---
# Design Principles

<span class="badge core">Core</span> <span class="badge topic">OOPs</span> <span class="badge topic">Module 6: OOP Design and Lifecycle Management</span>

> [!abstract] Concept
> **Design principles** are guidelines that keep object-oriented code easy to change. The best known are the five **SOLID** principles, plus general rules like **DRY**, **KISS**, **YAGNI**, **composition over inheritance** and **program to an interface, not an implementation**.
>
> They all aim at the same thing: **low coupling** (classes depend on each other as little as possible) and **high cohesion** (each class does one focused job).

## Key Points

- **S**ingle Responsibility: one reason to change per class. See [[lld-003-single-responsibility-principle-srp|SRP]].
- **O**pen/Closed: open for extension, closed for modification (add new classes rather than editing old ones). See [[lld-004-open-closed-principle-ocp|OCP]].
- **L**iskov Substitution: subclasses must work anywhere the base class is expected. See [[lld-005-liskov-substitution-principle-lsp|LSP]].
- **I**nterface Segregation: many small interfaces beat one fat one. See [[lld-006-interface-segregation-principle-isp|ISP]].
- **D**ependency Inversion: depend on abstractions, and inject them. See [[lld-007-dependency-inversion-principle-dip|DIP]].
- **DRY** (don't repeat yourself), **KISS** (keep it simple), **YAGNI** (don't build what you don't need yet), and **favour composition over inheritance**. More in [[lld-002-software-design-principles|Software Design Principles]].

## Example

`OrderService` depends on the `MessageSender` **interface** (DIP), gets the concrete sender **injected** (composition), and adding a new channel means adding a class, not editing `OrderService` (OCP).

```mermaid
classDiagram
    class MessageSender {
        <<interface>>
        +send(to, text)
    }
    MessageSender <|.. EmailSender
    MessageSender <|.. SmsSender
    OrderService --> MessageSender : uses
    class OrderService {
        -MessageSender sender
        +ship(customer)
    }
```

**Java**

```java
interface MessageSender {
    void send(String to, String text);
}

class EmailSender implements MessageSender {
    public void send(String to, String text) { System.out.println("EMAIL to " + to + ": " + text); }
}

class SmsSender implements MessageSender {
    public void send(String to, String text) { System.out.println("SMS to " + to + ": " + text); }
}

class OrderService {
    private final MessageSender sender;          // depends on the abstraction, injected from outside
    OrderService(MessageSender sender) { this.sender = sender; }
    void ship(String customer) { sender.send(customer, "Your order shipped"); }
}

public class Main {
    public static void main(String[] args) {
        new OrderService(new EmailSender()).ship("asha@example.com");
        new OrderService(new SmsSender()).ship("+91-9000000000");
    }
}
```

**C++**

```cpp
#include <iostream>
#include <memory>
#include <string>
#include <utility>

class MessageSender {
public:
    virtual ~MessageSender() = default;
    virtual void send(const std::string& to, const std::string& text) = 0;
};

class EmailSender : public MessageSender {
public:
    void send(const std::string& to, const std::string& text) override {
        std::cout << "EMAIL to " << to << ": " << text << "\n";
    }
};

class SmsSender : public MessageSender {
public:
    void send(const std::string& to, const std::string& text) override {
        std::cout << "SMS to " << to << ": " << text << "\n";
    }
};

class OrderService {
    std::unique_ptr<MessageSender> sender;       // depends on the abstraction, injected from outside
public:
    explicit OrderService(std::unique_ptr<MessageSender> s) : sender(std::move(s)) {}
    void ship(const std::string& customer) { sender->send(customer, "Your order shipped"); }
};

int main() {
    OrderService(std::make_unique<EmailSender>()).ship("asha@example.com");
    OrderService(std::make_unique<SmsSender>()).ship("+91-9000000000");
}
```

Output (both):
```text
EMAIL to asha@example.com: Your order shipped
SMS to +91-9000000000: Your order shipped
```

## Interview Questions

> [!question]- What does 'program to an interface, not an implementation' mean?
> Declare variables, fields and parameters using an abstract type (interface or abstract class) rather than a concrete class. The code then works with any implementation, which makes it easy to swap behaviour and to test with fakes.

> [!question]- Why favour composition over inheritance?
> Inheritance couples a subclass tightly to its parent's internals and is fixed at compile time; deep hierarchies become fragile. Composition assembles behaviour from small objects that can be swapped at runtime, keeps classes focused, and avoids inheriting methods that don't make sense.

> [!question]- What are coupling and cohesion?
> Coupling is how much one class depends on others; low coupling means changes stay local. Cohesion is how closely related a class's responsibilities are; high cohesion means it does one well-defined job. Good designs aim for low coupling and high cohesion.

---
[[oops-031-file-handling|← Prev]] · [[00-oops-index|OOPs]] · [[oops-033-object-lifecycle|Next →]]

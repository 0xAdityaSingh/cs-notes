---
course: Low-Level Design
module: 2
module_name: "Solid Principles"
order: 7
title: "Dependency Inversion Principle (DIP)"
difficulty: Core
tags: [lld, lld-module-2]
status: todo
---
# Dependency Inversion Principle (DIP)

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 2: Solid Principles</span>

> [!abstract] Concept
> The **Dependency Inversion Principle (DIP)** says **high-level modules shouldn't depend on low-level modules; both should depend on abstractions**, and abstractions shouldn't depend on details. Business logic talks to an interface (`MessageSender`), and concrete details (`EmailSender`, `SmsSender`) implement it and are **injected** from outside.

## Key Points

- Without DIP: `OrderService` creates `MySqlDatabase` directly, so it can't be tested or switched to another DB.
- With DIP: `OrderService` depends on `Database` (interface); the concrete class is passed in.
- Usually implemented with **dependency injection** (constructor injection is the clearest).
- Makes code testable (inject fakes/mocks) and swappable.
- The interface is owned by the high-level policy, not the low-level detail ("inversion").
- DIP ≠ DI: DIP is the principle; DI is a technique to achieve it.

## Example

**Violates DIP:** the service is hard-wired to email.

```cpp
#include <iostream>
#include <string>

class EmailSender {
public:
    void send(const std::string& msg) { std::cout << "email: " << msg << "\n"; }
};

class NotificationService {
public:
    void notify(const std::string& msg) { email_.send(msg); }  // concrete dependency
private:
    EmailSender email_;
};
```

**Follows DIP:** the service depends on an abstraction, and the concrete sender is injected.

```cpp
#include <iostream>
#include <memory>
#include <string>

class MessageSender {                    // abstraction owned by the high-level module
public:
    virtual ~MessageSender() = default;
    virtual void send(const std::string& msg) = 0;
};

class EmailSender : public MessageSender {
public:
    void send(const std::string& msg) override { std::cout << "email: " << msg << "\n"; }
};

class SmsSender : public MessageSender {
public:
    void send(const std::string& msg) override { std::cout << "sms: " << msg << "\n"; }
};

class NotificationService {
public:
    explicit NotificationService(std::unique_ptr<MessageSender> s) : sender_(std::move(s)) {}
    void notify(const std::string& msg) { sender_->send(msg); }
private:
    std::unique_ptr<MessageSender> sender_;
};

int main() {
    NotificationService viaEmail(std::make_unique<EmailSender>());
    NotificationService viaSms(std::make_unique<SmsSender>());
    viaEmail.notify("order shipped");
    viaSms.notify("order shipped");
}
```

```mermaid
classDiagram
    class NotificationService {
        -sender_: unique_ptr~MessageSender~
        +notify(msg)
    }
    class MessageSender {
        <<interface>>
        +send(msg)
    }
    class EmailSender
    class SmsSender
    NotificationService --> MessageSender : depends on
    MessageSender <|.. EmailSender
    MessageSender <|.. SmsSender
```

## Interview Questions

> [!question]- What does the Dependency Inversion Principle state?
> High-level modules should not depend on low-level modules; both should depend on abstractions. Abstractions should not depend on details; details should depend on abstractions.

> [!question]- What's the difference between DIP and dependency injection?
> DIP is a design principle about the direction of dependencies (toward abstractions). Dependency injection is a technique (passing dependencies in via constructor, setter or framework) commonly used to implement DIP.

> [!question]- How does DIP improve testability?
> Because the class depends on an interface, tests can inject a fake or mock implementation (e.g. an in-memory repository) instead of a real database, network or file system.

---
[[lld-006-interface-segregation-principle-isp|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-008-unified-modeling-language-uml|Next →]]

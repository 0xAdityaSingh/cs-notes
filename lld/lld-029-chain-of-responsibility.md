---
course: Low-Level Design
module: 6
module_name: "Behavioural Design Patterns"
order: 29
title: "Chain of Responsibility"
difficulty: Core
tags: [lld, lld-module-6]
status: todo
---
# Chain of Responsibility

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 6: Behavioural Design Patterns</span>

> [!abstract] Concept
> **Chain of Responsibility** passes a request along a **chain of handlers**. Each handler either **handles** the request or **passes it to the next** handler. The sender doesn't know which handler will process it, and handlers can be added, removed or reordered at run time.

## Key Points

- Participants: **Handler** (with a `next` pointer and `handle()`), **ConcreteHandlers**, **Client** that sends to the first handler.
- Decouples sender and receivers; the chain is configured, not hard-coded.
- Variants: **stop at first handler that handles it** (support escalation, approvals) or **every handler processes it** (middleware pipelines, logging filters).
- Examples: HTTP middleware (auth, rate limit, logging), ATM cash dispensing (2000s, 500s, 100s), expense approvals, exception handling.
- Pitfall: a request may reach the end **unhandled**; always define a default.
- Long chains are harder to debug and cost a little per hop.

## Example

**Problem:** an expense must be approved by a Team Lead (up to 1,000), Manager (up to 10,000) or Director (anything larger), escalating as needed.

```mermaid
classDiagram
    class Approver {
        <<abstract>>
        -next Approver
        +setNext(Approver) Approver
        +approve(amount)
        #canApprove(amount)* bool
    }
    class TeamLead
    class Manager
    class Director
    Approver <|-- TeamLead
    Approver <|-- Manager
    Approver <|-- Director
    Approver --> Approver : next
```

```mermaid
sequenceDiagram
    participant C as Client
    participant T as TeamLead
    participant M as Manager
    participant D as Director
    C->>T: approve(5000)
    T->>M: over my limit, pass on
    M-->>C: approved by Manager
```

```cpp
#include <iostream>
#include <memory>
#include <string>
using namespace std;

class Approver {
    shared_ptr<Approver> next;
protected:
    virtual bool canApprove(double amount) const = 0;
    virtual string title() const = 0;
public:
    shared_ptr<Approver> setNext(shared_ptr<Approver> n) { next = n; return n; }
    void approve(double amount) {
        if (canApprove(amount)) cout << amount << " approved by " << title() << endl;
        else if (next) next->approve(amount);
        else cout << amount << " rejected: nobody can approve it" << endl;
    }
    virtual ~Approver() = default;
};

class TeamLead : public Approver {
    bool canApprove(double a) const override { return a <= 1000; }
    string title() const override { return "Team Lead"; }
};
class Manager : public Approver {
    bool canApprove(double a) const override { return a <= 10000; }
    string title() const override { return "Manager"; }
};
class Director : public Approver {
    bool canApprove(double a) const override { return a <= 100000; }
    string title() const override { return "Director"; }
};

int main() {
    auto lead = make_shared<TeamLead>();
    lead->setNext(make_shared<Manager>())->setNext(make_shared<Director>());
    lead->approve(500);
    lead->approve(5000);
    lead->approve(50000);
    lead->approve(500000);
}
```

**When to use:** several objects may handle a request and the handler isn't known in advance, or you want a configurable processing pipeline. **Pitfalls:** unhandled requests, hard-to-trace flow.

## Interview Questions

> [!question]- Give real-world examples of Chain of Responsibility.
> Web framework middleware (authentication, logging, rate limiting), approval workflows, customer support escalation, ATM note dispensing, GUI event bubbling, and logging frameworks passing records through filters.

> [!question]- What happens if no handler in the chain handles the request?
> It falls off the end unhandled. A good design adds a default/terminal handler or reports the failure explicitly so requests aren't silently dropped.

> [!question]- Chain of Responsibility vs Decorator?
> Both link objects in a chain. A decorator always delegates and adds behaviour around the call. A chain handler may handle the request and stop the chain, so usually only one handler (or a subset) does the work.

---
[[lld-028-state-pattern|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-030-visitor-pattern|Next →]]

---
course: Low-Level Design
module: 6
module_name: "Behavioural Design Patterns"
order: 28
title: "State Pattern"
difficulty: Core
tags: [lld, lld-module-6]
status: todo
---
# State Pattern

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 6: Behavioural Design Patterns</span>

> [!abstract] Concept
> The **State** pattern lets an object **change its behaviour when its internal state changes**, as if it changed class. Each state is a separate class implementing the same interface, and the context **delegates** to its current state object. State-specific `if/switch` blocks spread across methods are replaced by polymorphism.

## Key Points

- Participants: **Context** (holds the current state), **State** interface, **ConcreteStates**.
- States usually decide the **transitions** (`ctx.setState(next)`).
- Each state's rules live in one class → easy to add a state without touching others.
- Models finite state machines: vending machines, orders (placed, shipped, delivered), traffic lights, TCP connections.
- States without data can be shared singletons; states with data are per-context.
- Pitfall: many small classes; for 2–3 trivial states, an `enum` + `switch` is simpler.

## Example

**Problem:** a document moves through Draft, Moderation and Published, and `publish()` must behave differently in each.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Draft
    Draft --> Moderation: publish()
    Moderation --> Published: approve
    Moderation --> Draft: reject
    Published --> Draft: edit
```

```mermaid
classDiagram
    class DocState {
        <<interface>>
        +publish(Document)
        +reject(Document)
        +name() string
    }
    class Document {
        -state DocState
        +setState(DocState)
        +publish()
        +reject()
    }
    class Draft
    class Moderation
    class Published
    DocState <|.. Draft
    DocState <|.. Moderation
    DocState <|.. Published
    Document o-- DocState
```

```cpp
#include <iostream>
#include <memory>
#include <string>
using namespace std;

class Document;
class DocState {
public:
    virtual void publish(Document& d) = 0;
    virtual void reject(Document& d) = 0;
    virtual string name() const = 0;
    virtual ~DocState() = default;
};

class Document {
    unique_ptr<DocState> state;
public:
    Document();
    void setState(unique_ptr<DocState> s) { state = move(s); cout << "  state -> " << state->name() << endl; }
    void publish() { state->publish(*this); }
    void reject() { state->reject(*this); }
};

class Draft : public DocState {
public:
    void publish(Document& d) override;
    void reject(Document&) override { cout << "  Draft: nothing to reject" << endl; }
    string name() const override { return "Draft"; }
};
class Moderation : public DocState {
public:
    void publish(Document& d) override;
    void reject(Document& d) override { d.setState(make_unique<Draft>()); }
    string name() const override { return "Moderation"; }
};
class Published : public DocState {
public:
    void publish(Document&) override { cout << "  Already published" << endl; }
    void reject(Document&) override { cout << "  Can't reject a published doc" << endl; }
    string name() const override { return "Published"; }
};

void Draft::publish(Document& d) { d.setState(make_unique<Moderation>()); }
void Moderation::publish(Document& d) { d.setState(make_unique<Published>()); }
Document::Document() : state(make_unique<Draft>()) {}

int main() {
    Document doc;
    doc.publish();   // Draft -> Moderation
    doc.reject();    // Moderation -> Draft
    doc.publish();   // Draft -> Moderation
    doc.publish();   // Moderation -> Published
    doc.publish();   // Already published
}
```

**When to use:** behaviour depends heavily on state and there are many states/transitions. **Pitfalls:** states coupled to each other through transitions; class count grows with states.

## Interview Questions

> [!question]- State vs Strategy?
> Structurally similar (context delegates to an interface). Strategy is chosen by the client and strategies are independent. State objects represent the context's internal condition and typically trigger transitions themselves, so behaviour changes automatically as the object's state changes.

> [!question]- Who should decide state transitions: the context or the states?
> Either. Letting states decide keeps transition logic next to the behaviour and makes adding states easy, but couples states to each other. Letting the context decide (e.g. a transition table) centralises the state machine but grows the context.

> [!question]- When is the State pattern overkill?
> When there are only two or three states with little behaviour each, or transitions rarely change; a simple enum with a switch is clearer then.

---
[[lld-027-template-method|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-029-chain-of-responsibility|Next →]]

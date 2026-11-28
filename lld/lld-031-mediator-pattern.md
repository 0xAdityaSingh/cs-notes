---
course: Low-Level Design
module: 6
module_name: "Behavioural Design Patterns"
order: 31
title: "Mediator Pattern"
difficulty: Core
tags: [lld, lld-module-6]
status: todo
---
# Mediator Pattern

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 6: Behavioural Design Patterns</span>

> [!abstract] Concept
> The **Mediator** pattern puts a **central object in charge of how a group of objects interact**. Instead of components talking to each other directly (many-to-many links), each talks only to the **mediator**, which decides who else should react. This turns a tangled web of references into a hub-and-spoke design.

## Key Points

- Participants: **Mediator** interface, **ConcreteMediator**, **Colleagues** that hold a reference to the mediator.
- Reduces coupling from N×N direct references to N references to one mediator.
- Colleagues become reusable because they don't know each other.
- Examples: chat rooms, air traffic control, UI dialogs (checkbox enables a button), auction systems.
- Pitfall: the mediator can grow into a **god object** holding all the logic.
- Mediator vs Observer: Observer is one-way broadcast; a mediator coordinates two-way interactions and contains the rules.

## Example

**Problem:** users in a chat room should message each other without each user holding references to every other user.

```mermaid
classDiagram
    class ChatMediator {
        <<interface>>
        +join(User)
        +send(message, from)
    }
    class ChatRoom {
        -users list~User~
        +join(User)
        +send(message, from)
    }
    class User {
        -name string
        -room ChatMediator
        +send(message)
        +receive(message, from)
    }
    ChatMediator <|.. ChatRoom
    ChatRoom o-- User
    User --> ChatMediator
```

```mermaid
sequenceDiagram
    participant A as Alice
    participant R as ChatRoom
    participant B as Bob
    participant C as Carol
    A->>R: send("hi")
    R->>B: receive("hi", Alice)
    R->>C: receive("hi", Alice)
```

```cpp
#include <iostream>
#include <string>
#include <vector>
using namespace std;

class User;
class ChatMediator {
public:
    virtual void join(User* u) = 0;
    virtual void send(const string& msg, const User* from) = 0;
    virtual ~ChatMediator() = default;
};

class User {
    string name;
    ChatMediator& room;
public:
    User(string n, ChatMediator& r) : name(move(n)), room(r) { room.join(this); }
    const string& getName() const { return name; }
    void send(const string& msg) { room.send(msg, this); }
    void receive(const string& msg, const User* from) const {
        cout << "[" << name << "] " << from->getName() << ": " << msg << endl;
    }
};

class ChatRoom : public ChatMediator {
    vector<User*> users;
public:
    void join(User* u) override { users.push_back(u); }
    void send(const string& msg, const User* from) override {
        for (User* u : users)
            if (u != from) u->receive(msg, from);   // routing rule lives here
    }
};

int main() {
    ChatRoom room;
    User alice("Alice", room), bob("Bob", room), carol("Carol", room);
    alice.send("hi all");
    bob.send("hey Alice");
}
```

**When to use:** many objects interact in complex but well-defined ways. **Pitfalls:** god-object mediator; one more indirection to debug.

## Interview Questions

> [!question]- What problem does the Mediator pattern solve?
> It removes direct many-to-many dependencies between components by routing their communication through one mediator, which simplifies the components and centralises interaction rules.

> [!question]- Mediator vs Observer?
> Observer is a one-to-many broadcast: the subject notifies observers and doesn't contain interaction logic. Mediator coordinates two-way communication among peers and owns the rules of who reacts to what. Mediators are often implemented using observer-style notifications.

> [!question]- What is the main risk of the Mediator pattern?
> The mediator can accumulate all the interaction logic and become a large, hard-to-maintain god object; splitting it by feature or use case helps.

---
[[lld-030-visitor-pattern|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-032-memento-pattern|Next →]]

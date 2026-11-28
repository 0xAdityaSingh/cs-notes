---
course: Low-Level Design
module: 6
module_name: "Behavioural Design Patterns"
order: 24
title: "Observer Pattern"
difficulty: Core
tags: [lld, lld-module-6]
status: todo
---
# Observer Pattern

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 6: Behavioural Design Patterns</span>

> [!abstract] Concept
> The **Observer** pattern defines a **one-to-many dependency**: when one object (the **subject**) changes state, all its registered **observers** are notified automatically. The subject doesn't know the concrete observer classes, only that they implement an `update()` interface. It's the basis of event listeners, pub-sub and reactive UIs.

## Key Points

- Participants: **Subject** (`attach`, `detach`, `notify`), **Observer** (`update`), concrete subjects and observers.
- **Loose coupling:** subjects and observers can change independently; new observers need no change to the subject.
- **Push model:** the subject sends the changed data in `update(data)`. **Pull model:** observers query the subject after being notified.
- Used in GUI event handlers, stock tickers, notification systems, MVC (model notifies views).
- Pitfalls: **memory leaks** from observers never detached (lapsed listener), unexpected update cascades, notification order not guaranteed.
- Notifying synchronously inside the subject's state change can cause re-entrancy bugs.

## Example

**Problem:** when a stock price changes, several displays (mobile app, email alert) must update, without the stock class knowing about each of them.

```mermaid
classDiagram
    class Observer {
        <<interface>>
        +update(symbol, price)
    }
    class Stock {
        -observers list~Observer~
        -price double
        +attach(Observer)
        +detach(Observer)
        +setPrice(double)
        -notifyAll()
    }
    class MobileApp {
        +update(symbol, price)
    }
    class EmailAlert {
        -threshold double
        +update(symbol, price)
    }
    Observer <|.. MobileApp
    Observer <|.. EmailAlert
    Stock o-- Observer : notifies
```

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Stock
    participant M as MobileApp
    participant E as EmailAlert
    C->>S: setPrice(105)
    S->>M: update("ACME", 105)
    S->>E: update("ACME", 105)
    E-->>E: price above threshold, send email
```

```cpp
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

class Observer {
public:
    virtual void update(const string& symbol, double price) = 0;
    virtual ~Observer() = default;
};

class Stock {
    string symbol;
    double price = 0;
    vector<Observer*> observers;  // non-owning: observers must detach before they die
public:
    explicit Stock(string s) : symbol(move(s)) {}
    void attach(Observer* o) { observers.push_back(o); }
    void detach(Observer* o) { observers.erase(remove(observers.begin(), observers.end(), o), observers.end()); }
    void setPrice(double p) {
        price = p;
        for (Observer* o : observers) o->update(symbol, price);
    }
};

class MobileApp : public Observer {
public:
    void update(const string& s, double p) override { cout << "[App] " << s << " = " << p << endl; }
};

class EmailAlert : public Observer {
    double threshold;
public:
    explicit EmailAlert(double t) : threshold(t) {}
    void update(const string& s, double p) override {
        if (p > threshold) cout << "[Email] " << s << " crossed " << threshold << endl;
    }
};

int main() {
    Stock acme("ACME");
    MobileApp app;
    EmailAlert alert(100);
    acme.attach(&app);
    acme.attach(&alert);
    acme.setPrice(98);
    acme.setPrice(105);
    acme.detach(&app);
    acme.setPrice(110);   // only the email alert reacts now
}
```

**When to use:** one change must fan out to an open-ended set of listeners. **Pitfalls:** always detach (or use `weak_ptr`) to avoid dangling observers; keep `update()` fast or hand work off to a queue.

## Interview Questions

> [!question]- Push vs pull model in Observer?
> Push: the subject sends the changed data as arguments to update(), which is simple but may send data observers don't need. Pull: the subject only signals a change and observers query the state they care about, which is more flexible but couples observers to the subject's getters.

> [!question]- Observer vs Pub-Sub?
> In Observer, the subject holds direct references to observers and calls them synchronously. In Pub-Sub, publishers and subscribers never know each other; a broker or event bus routes messages by topic, often asynchronously and across processes.

> [!question]- What is the lapsed listener problem?
> An observer that is no longer needed but was never detached stays referenced by the subject, so it can't be freed (memory leak) and keeps receiving updates. Fix by always detaching, or holding observers via weak references.

---
[[lld-023-iterator-pattern|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-025-strategy-pattern|Next →]]

---
course: Low-Level Design
module: 12
module_name: "Interview Problems (Part-2)"
order: 57
title: "PubSub System Code"
difficulty: Pro
tags: [lld, lld-module-12]
status: todo
---
# PubSub System Code

<span class="badge pro">Pro</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 12: Interview Problems (Part-2)</span>

> [!abstract] Concept
> The code implements the [[lld-056-pubsub-system-design|Pub/Sub design]] with a thread-safe `Broker`. Topics map to subscriber lists. The broker uses a **`shared_mutex`**: subscribe and unsubscribe take an exclusive lock, while `publish` takes a shared lock so many publishers can deliver at once. Each subscriber protects its own state with its own mutex.

## Key Points

- `shared_mutex` gives many concurrent publishers (readers of the topic map) and exclusive subscription changes (writers).
- Subscribers are held by `shared_ptr`, so one unsubscribing during delivery can't leave a dangling pointer.
- `publish` copies the subscriber list under the lock, then delivers **outside** it, so a slow subscriber never holds the broker lock.
- Each subscriber has its own mutex because messages for it can arrive from several publisher threads at once.
- Per-topic order is preserved for each publisher thread; there's no global order across topics or publishers.
- The demo is deterministic: threads publish to separate topics, and results are printed after `join()`.

## Example

```cpp
#include <algorithm>
#include <iostream>
#include <map>
#include <memory>
#include <mutex>
#include <shared_mutex>
#include <string>
#include <thread>
#include <vector>
using namespace std;

struct Message { string topic; string payload; };

class Subscriber {
public:
    virtual ~Subscriber() = default;
    virtual void onMessage(const Message& m) = 0;
};

class CollectingSubscriber : public Subscriber {
    mutable mutex m;
    vector<string> received;
public:
    string name;
    explicit CollectingSubscriber(string n) : name(std::move(n)) {}
    void onMessage(const Message& msg) override {
        lock_guard<mutex> g(m);
        received.push_back(msg.topic + ":" + msg.payload);
    }
    vector<string> messages() const { lock_guard<mutex> g(m); return received; }
};

class Broker {
    map<string, vector<shared_ptr<Subscriber>>> topics;
    mutable shared_mutex lock;
public:
    void subscribe(const string& topic, shared_ptr<Subscriber> s) {
        unique_lock<shared_mutex> g(lock);
        topics[topic].push_back(std::move(s));
    }
    void unsubscribe(const string& topic, const shared_ptr<Subscriber>& s) {
        unique_lock<shared_mutex> g(lock);
        auto& subs = topics[topic];
        subs.erase(remove(subs.begin(), subs.end(), s), subs.end());
    }
    int publish(const string& topic, const string& payload) {
        vector<shared_ptr<Subscriber>> subs;
        {
            shared_lock<shared_mutex> g(lock);   // many publishers at once
            auto it = topics.find(topic);
            if (it == topics.end()) return 0;
            subs = it->second;                  // copy, then deliver outside the lock
        }
        Message m{topic, payload};
        for (auto& s : subs) s->onMessage(m);
        return (int)subs.size();
    }
};

int main() {
    Broker broker;
    auto billing = make_shared<CollectingSubscriber>("billing");
    auto shipping = make_shared<CollectingSubscriber>("shipping");
    auto audit = make_shared<CollectingSubscriber>("audit");

    broker.subscribe("orders", billing);
    broker.subscribe("orders", shipping);
    broker.subscribe("orders", audit);
    broker.subscribe("payments", audit);

    // Two publishers on different threads, each on its own topic.
    thread orderPublisher([&] {
        for (int i = 1; i <= 3; i++) broker.publish("orders", "order-" + to_string(i));
    });
    thread paymentPublisher([&] {
        for (int i = 1; i <= 2; i++) broker.publish("payments", "payment-" + to_string(i));
    });
    orderPublisher.join();
    paymentPublisher.join();

    broker.unsubscribe("orders", shipping);
    int delivered = broker.publish("orders", "order-4");
    cout << "order-4 delivered to " << delivered << " subscribers\n";

    for (auto& s : {billing, shipping, audit}) {
        auto msgs = s->messages();
        sort(msgs.begin(), msgs.end());     // cross-topic order isn't guaranteed; sort for stable output
        cout << s->name << " (" << msgs.size() << "):";
        for (auto& m : msgs) cout << " " << m;
        cout << "\n";
    }
}
```

## Interview Questions

> [!question]- Why copy the subscriber list before delivering?
> So the broker lock is held only briefly. Delivering while holding the lock would block every subscribe, unsubscribe and (with an exclusive lock) every other publisher until the slowest subscriber finished.

> [!question]- How would you make delivery asynchronous?
> Give each subscriber a thread-safe queue plus a worker thread. `publish` pushes the message to each subscriber's queue and returns immediately; workers pop and call `onMessage`. Add a bounded size and a back-pressure or drop policy.

> [!question]- How would you add message filtering (e.g. only orders above $100)?
> Store a predicate with each subscription (`subscribe(topic, subscriber, filter)`) and evaluate it before delivery, so subscribers only receive messages they care about.

---
[[lld-056-pubsub-system-design|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-058-atm-machine-design|Next →]]

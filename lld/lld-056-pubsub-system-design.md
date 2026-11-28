---
course: Low-Level Design
module: 12
module_name: "Interview Problems (Part-2)"
order: 56
title: "PubSub System Design"
difficulty: Core
tags: [lld, lld-module-12]
status: todo
---
# PubSub System Design

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 12: Interview Problems (Part-2)</span>

> [!abstract] Concept
> Design a **publish-subscribe (Pub/Sub) system**. **Publishers** send messages to named **topics** without knowing who receives them. **Subscribers** register interest in topics and receive every message published there. A central **broker** decouples the two sides, like a simplified Kafka, Google Pub/Sub or Redis Pub/Sub.

## Key Points

- **Functional:** create topics; subscribe and unsubscribe; publish a message to a topic; deliver each message to all current subscribers of that topic.
- **Non-functional:** thread-safe (many publishers and subscribers concurrently), per-topic ordering, publishers not blocked by slow subscribers, extensible delivery (push, pull, retries).
- **Core entities:** `Broker`, `Topic`, `Message`, `Subscriber` (interface), `Publisher`.
- Delivery semantics to discuss: at-most-once, at-least-once (acks + retries), exactly-once (hard; needs dedup).
- Slow subscribers: give each subscriber its own queue and worker so one slow consumer doesn't stall others.
- Persistence and replay (offsets, like Kafka) are extensions, not core requirements.

## Example

**Class diagram**

```mermaid
classDiagram
    class Broker {
        -Map topics
        -shared_mutex lock
        +createTopic(string name)
        +subscribe(string topic, Subscriber s)
        +unsubscribe(string topic, Subscriber s)
        +publish(string topic, Message m)
    }
    class Topic {
        +string name
        -List subscribers
        +addSubscriber(Subscriber s)
        +removeSubscriber(Subscriber s)
        +broadcast(Message m)
    }
    class Message {
        +string topic
        +string payload
        +long timestamp
    }
    class Subscriber {
        <<interface>>
        +onMessage(Message m)
    }
    class Publisher {
        -Broker broker
        +publish(string topic, string payload)
    }
    class LoggingSubscriber
    class AlertSubscriber
    Broker --> Topic
    Topic --> Subscriber
    Publisher --> Broker
    Subscriber <|.. LoggingSubscriber
    Subscriber <|.. AlertSubscriber
    Broker ..> Message
```

**Publishing a message**

```mermaid
sequenceDiagram
    participant P as Publisher
    participant B as Broker
    participant T as Topic "orders"
    participant S1 as Subscriber 1
    participant S2 as Subscriber 2
    P->>B: publish("orders", message)
    B->>T: broadcast(message)
    T->>S1: onMessage(message)
    T->>S2: onMessage(message)
```

**Patterns used**
- [[lld-024-observer-pattern|Observer]]: subscribers are observers of a topic; Pub/Sub adds a broker in between so publishers and subscribers never reference each other.
- [[lld-011-singleton-design-pattern|Singleton]] (optional): one broker instance per process.
- [[lld-025-strategy-pattern|Strategy]]: delivery policy (synchronous, async queue, retry with backoff) can be swapped.

## Interview Questions

> [!question]- Observer vs Pub/Sub?
> In Observer, the subject holds direct references to observers and notifies them itself. In Pub/Sub, a broker sits in between: publishers and subscribers only know topic names, which decouples them fully and allows asynchronous, distributed delivery.

> [!question]- How do you stop a slow subscriber from blocking publishers?
> Give each subscriber its own bounded queue and worker thread. `publish` only enqueues (fast), and each worker delivers at its own pace. When a queue is full, apply a policy: drop, block, or spill to disk.

> [!question]- How would you guarantee at-least-once delivery?
> Persist messages, have subscribers acknowledge each one, and redeliver unacknowledged messages after a timeout. Subscribers must then be idempotent, since duplicates are possible.

---
[[lld-055-task-management-system-code|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-057-pubsub-system-code|Next →]]

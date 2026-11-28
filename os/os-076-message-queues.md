---
course: Operating Systems
module: 8
module_name: "System Calls and Inter-Process Communication"
order: 76
title: "Message Queues"
difficulty: Core
tags: [os, os-module-8]
status: todo
---
# Message Queues

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 8: System Calls and Inter-Process Communication</span>

> [!abstract] Concept
> A **message queue** is a kernel-managed list of **discrete messages**. Processes **send** messages to a queue and **receive** them later, without both having to be running at the same time. Unlike pipes, message boundaries are preserved and messages can carry **types or priorities**.

## Key Points

- System V: `msgget`, `msgsnd`, `msgrcv`, `msgctl` (messages have a `long mtype`).
- POSIX: `mq_open`, `mq_send`, `mq_receive` (with a message priority), `mq_notify`.
- Asynchronous: the sender doesn't wait for the receiver (unless the queue is full).
- Receivers can select messages by type or priority (not strictly FIFO).
- Queues persist in the kernel until removed, even after processes exit.
- Application-level equivalents: RabbitMQ, Kafka, SQS (same idea, across machines).

## Example

```c
#include <mqueue.h>
mqd_t q = mq_open("/jobs", O_CREAT | O_RDWR, 0644, NULL);
mq_send(q, "job-42", 7, 5);              // priority 5

char buf[8192]; unsigned prio;
mq_receive(q, buf, sizeof buf, &prio);   // highest priority first
```

## Interview Questions

> [!question]- Message queue vs pipe?
> A message queue preserves message boundaries, supports types or priorities, persists independently of processes and lets unrelated processes communicate asynchronously. A pipe is a plain byte stream tied to open file descriptors.

> [!question]- Are message queues synchronous?
> No, sending is asynchronous: the sender continues after enqueueing (blocking only if the queue is full), and the receiver retrieves messages later.

> [!question]- What are the downsides of message queues?
> Each message is copied into and out of the kernel, there are size and count limits, and queues must be explicitly cleaned up.

---
[[os-075-pipes-and-named-pipes|← Prev]] · [[00-os-index|Operating Systems]] · [[os-077-shared-memory|Next →]]

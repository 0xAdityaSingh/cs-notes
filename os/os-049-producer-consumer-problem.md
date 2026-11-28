---
course: Operating Systems
module: 6
module_name: "Process Synchronization and Concurrency Control"
order: 49
title: "Producer-Consumer Problem"
difficulty: Core
tags: [os, os-module-6]
status: todo
---
# Producer-Consumer Problem

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 6: Process Synchronization and Concurrency Control</span>

> [!abstract] Concept
> In the **Producer-Consumer (bounded buffer)** problem, producers put items into a **fixed-size buffer** and consumers take them out. Producers must wait when the buffer is **full**, consumers must wait when it's **empty**, and buffer access must be **mutually exclusive**.

## Key Points

- Three semaphores: `mutex = 1`, `empty = N` (free slots), `full = 0` (filled slots).
- Producer: `wait(empty) → wait(mutex) → add → signal(mutex) → signal(full)`.
- Consumer: `wait(full) → wait(mutex) → remove → signal(mutex) → signal(empty)`.
- **Order matters:** doing `wait(mutex)` before `wait(empty)` can **deadlock** (holding the mutex while sleeping on a full buffer).
- Real-world: message queues, pipes, thread-pool task queues, logging pipelines.

## Example

```c
sem_t empty, full, mutex;   // init: empty = N, full = 0, mutex = 1

void producer() {
    while (1) {
        item x = produce();
        sem_wait(&empty);
        sem_wait(&mutex);
        buffer_add(x);
        sem_post(&mutex);
        sem_post(&full);
    }
}

void consumer() {
    while (1) {
        sem_wait(&full);
        sem_wait(&mutex);
        item x = buffer_remove();
        sem_post(&mutex);
        sem_post(&empty);
        consume(x);
    }
}
```

## Interview Questions

> [!question]- What semaphores are used in the bounded buffer problem and what are their initial values?
> mutex = 1 for buffer access, empty = N for free slots, and full = 0 for filled slots.

> [!question]- What happens if a producer calls wait(mutex) before wait(empty)?
> If the buffer is full, the producer sleeps on empty while holding the mutex; consumers can't take the mutex to free a slot, so everyone deadlocks.

> [!question]- Can producer-consumer be solved with condition variables instead?
> Yes: a mutex plus two condition variables (notFull, notEmpty). Producers wait on notFull, consumers on notEmpty, each re-checking the condition in a while loop.

---
[[os-048-mutex-vs-semaphores|← Prev]] · [[00-os-index|Operating Systems]] · [[os-050-condition-variables-in-os|Next →]]

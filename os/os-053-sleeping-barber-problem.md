---
course: Operating Systems
module: 6
module_name: "Process Synchronization and Concurrency Control"
order: 53
title: "Sleeping Barber Problem"
difficulty: Core
tags: [os, os-module-6]
status: todo
---
# Sleeping Barber Problem

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 6: Process Synchronization and Concurrency Control</span>

> [!abstract] Concept
> The **Sleeping Barber problem**: a barbershop has **one barber**, **one barber chair** and **N waiting chairs**. If there are no customers, the barber sleeps. An arriving customer wakes the barber if he's asleep, waits if a chair is free, or **leaves** if all chairs are taken. It models a server with a bounded waiting queue.

## Key Points

- Semaphores: `customers = 0` (waiting customers), `barber = 0` (barber ready), `mutex = 1` (protects `waiting`).
- Barber: `wait(customers)` → lock → `waiting--` → `signal(barber)` → unlock → cut hair.
- Customer: lock → if `waiting < N`: `waiting++`, `signal(customers)`, unlock, `wait(barber)`, get haircut; else unlock and leave.
- Avoids the race where a customer arrives just as the barber decides to sleep.
- Real-world analogy: a server thread with a bounded request queue that drops overflow.

## Example

```c
sem_t customers = 0, barber = 0, mutex = 1;
int waiting = 0;

void barber_thread() {
    while (1) {
        sem_wait(&customers);   // sleep until a customer arrives
        sem_wait(&mutex);
        waiting--;
        sem_post(&barber);      // call the next customer
        sem_post(&mutex);
        cut_hair();
    }
}

void customer_thread() {
    sem_wait(&mutex);
    if (waiting < N) {
        waiting++;
        sem_post(&customers);   // wake the barber if asleep
        sem_post(&mutex);
        sem_wait(&barber);      // wait for the barber
        get_haircut();
    } else {
        sem_post(&mutex);       // shop full, leave
    }
}
```

## Interview Questions

> [!question]- What does the sleeping barber problem model?
> A server (barber) and clients (customers) sharing a bounded waiting queue, where the server sleeps when idle and clients are turned away when the queue is full.

> [!question]- What race condition does the solution prevent?
> A customer checking that the barber is busy just as the barber finishes and goes to sleep. Both could then wait forever; semaphores make the check and the wakeup consistent.

> [!question]- What happens when all waiting chairs are full?
> The arriving customer releases the mutex and leaves without being served.

---
[[os-052-readers-writers-problem|← Prev]] · [[00-os-index|Operating Systems]] · [[os-054-dining-philosophers-problem|Next →]]

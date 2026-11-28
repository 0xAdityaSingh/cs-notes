---
course: Operating Systems
module: 6
module_name: "Process Synchronization and Concurrency Control"
order: 52
title: "Readers-Writers Problem"
difficulty: Core
tags: [os, os-module-6]
status: todo
---
# Readers-Writers Problem

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 6: Process Synchronization and Concurrency Control</span>

> [!abstract] Concept
> In the **Readers-Writers problem**, many threads read shared data and some write it. **Multiple readers** can read at the same time, but a **writer needs exclusive access**: no other writer and no readers. The challenge is doing this without starving either side.

## Key Points

- **First readers-writers problem (reader preference):** readers never wait unless a writer is already writing. Writers can starve.
- **Second problem (writer preference):** once a writer is waiting, new readers wait. Readers can starve.
- **Third / fair solution:** a queue (or turnstile semaphore) serves arrivals in order.
- Classic solution uses `rw_mutex = 1`, `mutex = 1`, `read_count = 0`; the first reader locks out writers, the last reader lets them in.
- In practice: `pthread_rwlock_t`, C++ `std::shared_mutex`.

## Example

Reader-preference solution:
```c
sem_t rw_mutex = 1, mutex = 1;
int read_count = 0;

void writer() {
    sem_wait(&rw_mutex);
    /* write */
    sem_post(&rw_mutex);
}

void reader() {
    sem_wait(&mutex);
    if (++read_count == 1) sem_wait(&rw_mutex);  // first reader locks out writers
    sem_post(&mutex);
    /* read */
    sem_wait(&mutex);
    if (--read_count == 0) sem_post(&rw_mutex);  // last reader lets writers in
    sem_post(&mutex);
}
```

## Interview Questions

> [!question]- What constraint does the readers-writers problem enforce?
> Any number of readers may access the data concurrently, but a writer requires exclusive access.

> [!question]- In the first readers-writers solution, who can starve?
> Writers: as long as readers keep arriving, read_count never drops to zero and the writer never gets rw_mutex.

> [!question]- What does `read_count` and its mutex do?
> read_count tracks active readers so only the first reader locks writers out and only the last reader lets them back in; the mutex protects read_count itself.

---
[[os-051-monitoring-in-os|← Prev]] · [[00-os-index|Operating Systems]] · [[os-053-sleeping-barber-problem|Next →]]

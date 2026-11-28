---
course: Operating Systems
module: 5
module_name: "Threads and Multithreading in Operating System"
order: 33
title: "POSIX Threads"
difficulty: Core
tags: [os, os-module-5]
status: todo
---
# POSIX Threads

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 5: Threads and Multithreading in Operating System</span>

> [!abstract] Concept
> **POSIX Threads (pthreads)** is the standard C API for creating and synchronising threads on UNIX-like systems. Its key calls create a thread, wait for it to finish, and protect shared data with mutexes and condition variables.

## Key Points

- `pthread_create(&tid, attr, func, arg)`: start a thread running `func(arg)`.
- `pthread_join(tid, &ret)`: wait for a thread to finish and get its return value.
- `pthread_exit(ret)`: end the calling thread.
- `pthread_detach(tid)`: the thread's resources are freed automatically when it ends (no join).
- Synchronization: `pthread_mutex_lock/unlock`, `pthread_cond_wait/signal`, `pthread_rwlock_*`.
- Compile with `-pthread`.

## Example

```c
#include <pthread.h>
#include <stdio.h>

int counter = 0;
pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;

void* work(void* arg) {
    for (int i = 0; i < 100000; i++) {
        pthread_mutex_lock(&lock);
        counter++;                 // protected update
        pthread_mutex_unlock(&lock);
    }
    return NULL;
}

int main() {
    pthread_t t1, t2;
    pthread_create(&t1, NULL, work, NULL);
    pthread_create(&t2, NULL, work, NULL);
    pthread_join(t1, NULL);
    pthread_join(t2, NULL);
    printf("%d\n", counter);      // 200000
}
```

## Interview Questions

> [!question]- What does pthread_join do?
> It blocks the calling thread until the target thread terminates, and optionally retrieves its return value. It also releases the finished thread's resources.

> [!question]- Difference between joinable and detached threads?
> A joinable thread must be joined to reclaim its resources and obtain its result; a detached thread's resources are released automatically when it ends, and it can't be joined.

> [!question]- What happens if two threads increment a shared counter without a mutex?
> `counter++` is a read-modify-write sequence, so the updates can interleave and some increments are lost. The final value ends up below what's expected.

---
[[os-032-multithreading-models-in-os|← Prev]] · [[00-os-index|Operating Systems]] · [[os-034-thread-pools|Next →]]

---
course: Operating Systems
module: 5
module_name: "Threads and Multithreading in Operating System"
order: 32
title: "Multithreading Models in OS"
difficulty: Core
tags: [os, os-module-5]
status: todo
---
# Multithreading Models in OS

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 5: Threads and Multithreading in Operating System</span>

> [!abstract] Concept
> **Multithreading models** describe how **user threads map onto kernel threads**: **many-to-one**, **one-to-one** and **many-to-many**. The mapping determines whether threads can run in parallel and what happens when one blocks.

## Key Points

- **Many-to-One (M:1):** many user threads on one kernel thread. Fast, but no parallelism, and one block blocks all (old green threads).
- **One-to-One (1:1):** each user thread has its own kernel thread. True parallelism; limited by kernel thread cost. Used by Linux and Windows.
- **Many-to-Many (M:N):** many user threads multiplexed onto a smaller or equal number of kernel threads. Flexible, but complex. Go's runtime works this way.
- **Two-level model:** M:N, but also allows binding a user thread to a kernel thread.

## Example

```mermaid
flowchart TB
    subgraph M1["Many-to-One"]
        a1((u)) --> k1[k]
        a2((u)) --> k1
        a3((u)) --> k1
    end
    subgraph O1["One-to-One"]
        b1((u)) --> j1[k]
        b2((u)) --> j2[k]
        b3((u)) --> j3[k]
    end
    subgraph MN["Many-to-Many"]
        c1((u)) --> m1[k]
        c2((u)) --> m1
        c3((u)) --> m2[k]
        c4((u)) --> m2
    end
```
`u` = user thread, `k` = kernel thread.

## Interview Questions

> [!question]- Explain the three multithreading models.
> Many-to-one maps all user threads to one kernel thread; one-to-one maps each user thread to its own kernel thread; many-to-many multiplexes many user threads onto several kernel threads.

> [!question]- Which model do Linux and Windows use?
> One-to-one: each pthread or Windows thread is backed by a kernel thread.

> [!question]- What's the drawback of many-to-one?
> No parallelism on multicore systems, and a blocking system call by any thread blocks the entire process.

---
[[os-031-user-level-threads-vs-kernel-level-threads|← Prev]] · [[00-os-index|Operating Systems]] · [[os-033-posix-threads|Next →]]

---
course: Operating Systems
module: 7
module_name: "Deadlock, Starvation, and Concurrency Bugs"
order: 58
title: "Wait-for Graph, Safe State, and Unsafe State"
difficulty: Core
tags: [os, os-module-7]
status: todo
---
# Wait-for Graph, Safe State, and Unsafe State

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 7: Deadlock, Starvation, and Concurrency Bugs</span>

> [!abstract] Concept
> A **wait-for graph** simplifies the RAG for single-instance resources by removing resource nodes: an edge **Pi → Pj** means Pi is waiting for a resource held by Pj. A **cycle means deadlock**. A **safe state** is one where the OS can find an order (a **safe sequence**) in which every process can finish; an **unsafe state** has no such guaranteed order.

## Key Points

- Wait-for graph: collapse P → R → P' into P → P'.
- Deadlock detection (single instances) = cycle detection in the wait-for graph: O(n²).
- **Safe state:** a safe sequence exists ⇒ **no deadlock**.
- **Unsafe state:** may lead to deadlock (not every unsafe state is deadlocked).
- **Deadlock ⊂ unsafe states**; avoidance algorithms keep the system in safe states only.

## Example

```mermaid
flowchart LR
    subgraph States[" "]
        direction TB
        S["Safe states: always a way out"]
        U["Unsafe states"]
        D["Deadlock"]
    end
    S -->|risky grant| U
    U -->|may end in| D
```
Every deadlocked state is unsafe, but an unsafe state is not necessarily deadlocked yet.

## Interview Questions

> [!question]- What is a wait-for graph?
> A graph with only process nodes, where Pi → Pj means Pi is waiting for a resource held by Pj. It's derived from the RAG by removing resource nodes; a cycle indicates deadlock for single-instance resources.

> [!question]- What is a safe state?
> A state in which there exists an order of all processes such that each process's remaining needs can be satisfied by the available resources plus those held by the processes before it.

> [!question]- Is every unsafe state a deadlock?
> No. An unsafe state only means the OS can't guarantee avoiding deadlock; whether it happens depends on future requests.

---
[[os-057-resource-allocation-graph|← Prev]] · [[00-os-index|Operating Systems]] · [[os-059-deadlock-prevention|Next →]]

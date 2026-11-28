---
course: Operating Systems
module: 7
module_name: "Deadlock, Starvation, and Concurrency Bugs"
order: 57
title: "Resource Allocation Graph"
difficulty: Core
tags: [os, os-module-7]
status: todo
---
# Resource Allocation Graph

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 7: Deadlock, Starvation, and Concurrency Bugs</span>

> [!abstract] Concept
> A **Resource Allocation Graph (RAG)** models the system's state: **processes** are circles, **resource types** are rectangles (with dots for instances). A **request edge** goes P → R; an **assignment edge** goes R → P. Cycles in the graph indicate a possible deadlock.

## Key Points

- **Request edge:** P → R (process waiting for the resource).
- **Assignment edge:** R → P (an instance is allocated to the process).
- **No cycle → no deadlock.**
- **Cycle + every resource has one instance → deadlock.**
- **Cycle + multiple instances → deadlock possible but not certain.**
- **Claim edge** (dashed, P → R) is used in avoidance: the process may request R in future.

## Example

```mermaid
flowchart LR
    P1((P1)) -->|request| R2[R2]
    R2 -->|assigned| P2((P2))
    P2 -->|request| R1[R1]
    R1 -->|assigned| P1
```
Single-instance resources with a cycle P1 → R2 → P2 → R1 → P1: **deadlock**.

## Interview Questions

> [!question]- What do edges in a resource allocation graph mean?
> P → R is a request edge (process waits for that resource); R → P is an assignment edge (an instance of the resource is held by that process).

> [!question]- Does a cycle in a RAG always mean deadlock?
> Only if every resource in the cycle has exactly one instance. With multiple instances, a cycle means deadlock is possible but not certain.

> [!question]- What is a claim edge?
> A dashed edge P → R in avoidance schemes, meaning P may request R in the future. It turns into a request edge when the request is actually made.

---
[[os-056-conditions-for-deadlock|← Prev]] · [[00-os-index|Operating Systems]] · [[os-058-wait-for-graph-safe-state-and-unsafe-state|Next →]]

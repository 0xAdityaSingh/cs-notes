---
course: DBMS
kind: lesson
module: 22
module_name: "Transaction Correctness and Concurrency"
order: 235
title: "Locks, two-phase locking and deadlock reasoning"
difficulty: 
tags: [dbms, dbms-module-22]
status: todo
---
# Locks, two-phase locking and deadlock reasoning

<span class="badge topic">DBMS</span> <span class="badge topic">Module 22: Transaction Correctness and Concurrency</span>

> [!abstract] Concept
> **Locks** control concurrent access: a **shared (S)** lock allows reading, an **exclusive (X)** lock allows writing. **Two-Phase Locking (2PL)** guarantees conflict serializability: each transaction has a **growing phase** (acquire locks, release none) followed by a **shrinking phase** (release locks, acquire none). **Strict 2PL** holds exclusive locks until commit, which also gives strict (cascadeless) schedules. 2PL can **deadlock**, so systems detect or prevent cycles.

## Key Points

- Compatibility: S–S compatible; S–X and X–X conflict.
- **Basic 2PL** → conflict serializable, but cascading aborts are possible.
- **Strict 2PL:** X locks held until commit/abort → strict schedules. **Rigorous 2PL:** all locks held until commit (used by most DBMSs).
- **Lock point:** the moment a transaction acquires its last lock; ordering transactions by lock point gives the equivalent serial order.
- Deadlock handling: **detection** with a wait-for graph (InnoDB), **timeouts**, or **prevention** schemes (wait-die, wound-wait using timestamps).
- **Wait-die:** older waits for younger; younger requesting from older dies. **Wound-wait:** older wounds (aborts) younger; younger waits for older.
- InnoDB adds **intention locks**, **gap** and **next-key** locks to prevent phantoms.

## Example

2PL phases for T1 (reads A, writes B):

![[gantt-9036ba5d.svg]]

Growing phase up to t=2 (lock point), shrinking phase at commit (strict 2PL releases everything at once).

Deadlock under 2PL:

```mermaid
flowchart LR
    T1 -->|"waits for X(B), held by"| T2
    T2 -->|"waits for X(A), held by"| T1
```
A cycle in the wait-for graph means deadlock: abort one transaction (the victim) and retry it.

## Interview Questions

> [!question]- What is two-phase locking?
> A protocol where each transaction acquires all its locks in a growing phase and releases them in a shrinking phase, never acquiring a lock after releasing one. It guarantees conflict-serializable schedules.

> [!question]- Why do databases use strict 2PL rather than basic 2PL?
> Basic 2PL can release write locks before commit, letting others read uncommitted data and causing cascading aborts. Strict 2PL holds exclusive locks until commit, giving strict, easily recoverable schedules.

> [!question]- Explain wait-die and wound-wait.
> Both use transaction timestamps (older = higher priority). Wait-die: an older transaction waits for a younger one; a younger one requesting a lock held by an older one aborts (dies). Wound-wait: an older transaction aborts (wounds) a younger lock holder; a younger one waits for an older one. Neither allows a cycle, so no deadlock.

---
[[dbms-234-recoverable-cascadeless-and-strict-schedules|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-236-isolation-levels-and-mvcc|Next →]]

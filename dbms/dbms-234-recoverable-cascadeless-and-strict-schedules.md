---
course: DBMS
kind: lesson
module: 22
module_name: "Transaction Correctness and Concurrency"
order: 234
title: "Recoverable, Cascadeless, and Strict Schedules"
difficulty: 
tags: [dbms, dbms-module-22]
status: todo
---
# Recoverable, Cascadeless, and Strict Schedules

<span class="badge topic">DBMS</span> <span class="badge topic">Module 22: Transaction Correctness and Concurrency</span>

> [!abstract] Concept
> Serializability isn't enough if transactions can **abort**: we also need schedules that can be **recovered** cleanly. **Recoverable** schedules never commit a transaction that read uncommitted data before that data's writer commits. **Cascadeless** schedules go further and forbid reading uncommitted data at all, avoiding chains of aborts. **Strict** schedules also forbid **overwriting** uncommitted data, so undo can simply restore before-images.

## Key Points

- **Recoverable:** if Tj reads a value written by Ti, then Ti commits **before** Tj commits.
- **Cascading rollback:** Ti aborts → every Tj that read Ti's dirty data must abort too, recursively.
- **Cascadeless (ACA):** transactions read only **committed** data → no cascading rollbacks.
- **Strict:** no transaction reads **or writes** an item until the last writer of that item has committed or aborted.
- Hierarchy: strict ⊂ cascadeless ⊂ recoverable.
- **Strict 2PL** (hold write locks until commit) produces strict schedules; that's what real databases do.

## Example

| Schedule | Recoverable? | Cascadeless? | Strict? |
|---|---|---|---|
| `W1(A) R2(A) C2 C1` | No (T2 commits before T1) | No | No |
| `W1(A) R2(A) C1 C2` | Yes | No (T2 read dirty A) | No |
| `W1(A) W2(A) C1 C2` | Yes | Yes (no dirty reads) | No (T2 overwrote dirty A) |
| `W1(A) C1 R2(A) W2(A) C2` | Yes | Yes | Yes |

```mermaid
sequenceDiagram
    participant T1
    participant T2
    participant T3
    T1->>T1: W(A)
    T2->>T2: R(A) dirty
    T3->>T3: R(A) dirty
    T1->>T1: ABORT
    Note over T2,T3: both must abort too: cascading rollback
```

## Interview Questions

> [!question]- What makes a schedule recoverable?
> For every pair where Tj reads data written by Ti, Ti commits before Tj commits. Then if Ti aborts, Tj hasn't committed yet and can be rolled back.

> [!question]- What is a cascading rollback and how is it avoided?
> When aborting one transaction forces aborting others that read its uncommitted data, and so on. It's avoided by cascadeless schedules, where transactions only read committed data.

> [!question]- Difference between cascadeless and strict schedules?
> Cascadeless forbids reading uncommitted data. Strict additionally forbids writing (overwriting) uncommitted data, so recovery can restore before-images directly.

---
[[dbms-233-serializability|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-235-locks-two-phase-locking-and-deadlock-reasoning|Next →]]

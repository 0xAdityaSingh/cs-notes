---
course: DBMS
kind: lesson
module: 22
module_name: "Transaction Correctness and Concurrency"
order: 232
title: "Transaction states, boundaries, schedules and anomalies"
difficulty: 
tags: [dbms, dbms-module-22]
status: todo
---
# Transaction states, boundaries, schedules and anomalies

<span class="badge topic">DBMS</span> <span class="badge topic">Module 22: Transaction Correctness and Concurrency</span>

> [!abstract] Concept
> A transaction moves through **states**: active, partially committed, committed, failed, aborted. When several transactions run concurrently, the interleaved sequence of their operations is a **schedule**. Some schedules produce results no serial order could, called **anomalies**: dirty reads, lost updates, non-repeatable reads, phantoms and write skew.

## Key Points

- **Active:** executing. **Partially committed:** last statement done, not yet durable. **Committed:** durable. **Failed:** can't proceed. **Aborted:** rolled back.
- **Transaction boundaries:** `START TRANSACTION` ... `COMMIT`/`ROLLBACK`; everything between is one atomic unit.
- **Serial schedule:** transactions run one after another. Always correct, no concurrency.
- **Dirty read:** reading data written by an uncommitted transaction.
- **Lost update:** two transactions read the same value, both write, one write overwrites the other.
- **Non-repeatable read:** re-reading a row returns a different value. **Phantom:** re-running a range query returns new rows.
- **Write skew:** two transactions read overlapping data, write different rows, and together break a constraint.

## Example

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Active
    Active --> PartiallyCommitted: last operation done
    PartiallyCommitted --> Committed: log flushed
    Active --> Failed: error
    PartiallyCommitted --> Failed: failure before durable
    Failed --> Aborted: rolled back
    Committed --> [*]
    Aborted --> [*]
```

**Lost update** with a balance of 100:

```mermaid
sequenceDiagram
    participant T1
    participant DB
    participant T2
    T1->>DB: read balance = 100
    T2->>DB: read balance = 100
    T1->>DB: write balance = 100 + 50 = 150
    T2->>DB: write balance = 100 - 30 = 70
    Note over DB: final 70, but the correct value is 120
```

## Interview Questions

> [!question]- What is a schedule?
> The order in which the operations (reads, writes, commits, aborts) of a set of concurrent transactions are executed, preserving each transaction's internal order.

> [!question]- Explain the lost update anomaly.
> Two transactions read the same value and then both write a new value computed from what they read. The second write overwrites the first, so one update is lost.

> [!question]- Non-repeatable read vs phantom read?
> A non-repeatable read is when re-reading the same row returns a different value because another transaction updated it. A phantom is when re-running a range query returns rows that weren't there before because another transaction inserted (or deleted) matching rows.

---
[[dbms-231-internal-working-of-transactions-timeout-and-deadlock|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-233-serializability|Next →]]

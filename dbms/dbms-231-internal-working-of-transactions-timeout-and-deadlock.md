---
course: DBMS
kind: lesson
module: 21
module_name: "Transactions and Access Control"
order: 231
title: "Internal Working of Transactions, Timeout and Deadlock"
difficulty: Pro
tags: [dbms, dbms-module-21]
status: todo
---
# Internal Working of Transactions, Timeout and Deadlock

<span class="badge pro">Pro</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 21: Transactions and Access Control</span>

> [!abstract] Concept
> Inside InnoDB a transaction writes changes to pages in the **buffer pool**, records how to **undo** them in the **undo log**, records how to **redo** them in the **redo log**, and takes **row locks**. If a transaction waits too long for a lock it gets a **lock wait timeout**. If two transactions wait on each other, InnoDB **detects the deadlock** immediately and rolls one back.

## Key Points

- **Undo log:** old row versions → used for ROLLBACK and for **MVCC** consistent reads.
- **Redo log:** physical change records flushed at COMMIT (with `innodb_flush_log_at_trx_commit = 1`) → durability after a crash.
- Data pages are flushed lazily later; the redo log makes that safe.
- **Lock wait timeout:** `innodb_lock_wait_timeout` (default **50 s**) → error 1205; only the statement is rolled back by default.
- **Deadlock:** InnoDB's detector finds the cycle and rolls back the transaction with the least work (error 1213); the app should **retry**.
- Diagnose with `SHOW ENGINE INNODB STATUS` (LATEST DETECTED DEADLOCK) and `performance_schema.data_locks`.
- Avoid deadlocks: access rows in a **consistent order**, keep transactions short, use proper indexes (fewer locked rows).

## Example

Two transfers lock the same two accounts in opposite order:

```mermaid
sequenceDiagram
    participant T1
    participant DB as InnoDB
    participant T2
    T1->>DB: UPDATE accounts ... WHERE id = 1 (locks row 1)
    T2->>DB: UPDATE accounts ... WHERE id = 2 (locks row 2)
    T1->>DB: UPDATE accounts ... WHERE id = 2 (waits for T2)
    T2->>DB: UPDATE accounts ... WHERE id = 1 (waits for T1)
    DB-->>T2: ERROR 1213 deadlock, T2 rolled back
    DB-->>T1: lock on row 2 granted, T1 continues
```

![[gantt-9ae7190c.svg]]

Fix: always lock the **lower account id first**, so both transactions queue on row 1 instead of crossing.

## Interview Questions

> [!question]- What's the difference between a lock wait timeout and a deadlock in InnoDB?
> A lock wait timeout means a transaction waited longer than innodb_lock_wait_timeout (default 50 s) for a lock held by another transaction; only the waiting statement fails. A deadlock is a cycle of waits; InnoDB detects it immediately and rolls back one whole transaction.

> [!question]- How should an application handle deadlock errors?
> Treat error 1213 as retryable: the victim transaction was rolled back completely, so retry the whole transaction (with a small backoff), and fix the root cause by ordering lock acquisition consistently.

> [!question]- What are the undo and redo logs used for?
> The undo log stores previous row versions to roll back transactions and serve MVCC consistent reads. The redo log records changes so committed transactions can be replayed after a crash, guaranteeing durability.

---
[[dbms-230-savepoint|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-232-transaction-states-boundaries-schedules-and-anomalies|Next →]]

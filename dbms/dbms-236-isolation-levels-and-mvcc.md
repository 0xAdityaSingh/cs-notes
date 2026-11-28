---
course: DBMS
kind: lesson
module: 22
module_name: "Transaction Correctness and Concurrency"
order: 236
title: "Isolation levels and MVCC"
difficulty: 
tags: [dbms, dbms-module-22]
status: todo
---
# Isolation levels and MVCC

<span class="badge topic">DBMS</span> <span class="badge topic">Module 22: Transaction Correctness and Concurrency</span>

> [!abstract] Concept
> **Isolation levels** trade correctness for concurrency by choosing which anomalies are allowed. SQL defines four: **READ UNCOMMITTED**, **READ COMMITTED**, **REPEATABLE READ**, **SERIALIZABLE**. InnoDB implements them with **MVCC** (multi-version concurrency control): readers see a **snapshot** built from undo-log versions, so plain reads never block writers. InnoDB's default is **REPEATABLE READ**.

## Key Points

- **MVCC:** each row keeps version info (trx id + undo pointer); a consistent read uses a **read view** to pick the version visible to it.
- READ COMMITTED: a new snapshot for **each statement**. REPEATABLE READ: one snapshot for the **whole transaction** (taken at the first read).
- Plain `SELECT` = non-locking consistent read; `SELECT ... FOR UPDATE` / `FOR SHARE` = locking read of the latest version.
- InnoDB REPEATABLE READ uses **next-key locks** (row + gap) for locking reads and writes, which prevents most phantoms.
- SERIALIZABLE in InnoDB turns plain SELECTs into `FOR SHARE` locking reads (when autocommit is off).
- Set with `SET TRANSACTION ISOLATION LEVEL READ COMMITTED;` (next transaction) or `SET SESSION ...`.

## Example

| Isolation level | Dirty read | Non-repeatable read | Phantom read |
|---|---|---|---|
| READ UNCOMMITTED | Possible | Possible | Possible |
| READ COMMITTED | Prevented | Possible | Possible |
| REPEATABLE READ | Prevented | Prevented | Possible in the SQL standard; InnoDB prevents most with MVCC + next-key locks |
| SERIALIZABLE | Prevented | Prevented | Prevented |

REPEATABLE READ snapshot in InnoDB:

```mermaid
sequenceDiagram
    participant T1 as T1 (REPEATABLE READ)
    participant DB as InnoDB
    participant T2
    T1->>DB: SELECT balance WHERE id = 1 → 100 (snapshot taken)
    T2->>DB: UPDATE balance = 200 WHERE id = 1, then COMMIT
    T1->>DB: SELECT balance WHERE id = 1 → still 100 (same snapshot)
    T1->>DB: SELECT ... FOR UPDATE → 200 (locking read sees latest)
```

## Interview Questions

> [!question]- What are the four SQL isolation levels and what does each prevent?
> READ UNCOMMITTED prevents nothing; READ COMMITTED prevents dirty reads; REPEATABLE READ also prevents non-repeatable reads; SERIALIZABLE also prevents phantoms and gives full serializability.

> [!question]- What is MVCC?
> Multi-version concurrency control: the database keeps older versions of rows so each transaction reads from a consistent snapshot. Readers don't block writers and writers don't block readers.

> [!question]- Does InnoDB's REPEATABLE READ allow phantoms?
> Consistent (non-locking) reads use one snapshot, so they don't see new rows. Locking reads and writes use next-key locks that block inserts into the scanned gaps, preventing phantoms there. Mixing plain and locking reads in one transaction can still show surprising results.

---
[[dbms-235-locks-two-phase-locking-and-deadlock-reasoning|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-237-optimistic-versus-pessimistic-concurrency|Next →]]

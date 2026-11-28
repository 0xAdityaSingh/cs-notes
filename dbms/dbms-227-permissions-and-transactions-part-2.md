---
course: DBMS
kind: lesson
module: 21
module_name: "Transactions and Access Control"
order: 227
title: "Permissions and Transactions Part-2"
difficulty: Core
tags: [dbms, dbms-module-21]
status: todo
---
# Permissions and Transactions Part-2

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 21: Transactions and Access Control</span>

> [!abstract] Concept
> A **transaction** is a group of SQL statements treated as **one unit of work**: either **all** of its changes are saved (`COMMIT`) or **none** are (`ROLLBACK`). Transactions give the **ACID** guarantees that let many clients change data concurrently without corrupting it.

## Key Points

- **Atomicity:** all or nothing (undo log rolls back partial work).
- **Consistency:** constraints hold before and after the transaction.
- **Isolation:** concurrent transactions don't see each other's partial work (degree set by the isolation level).
- **Durability:** once committed, changes survive crashes (redo log / WAL).
- Start with `START TRANSACTION` (or `BEGIN`); end with `COMMIT` or `ROLLBACK`.
- MySQL is in **autocommit** mode by default: each statement is its own transaction unless you start one explicitly.
- Only transactional engines (InnoDB) support this; MyISAM does not.

## Example

Transfer money: both updates must happen, or neither.

```sql
START TRANSACTION;
UPDATE accounts SET balance = balance - 500 WHERE id = 1;
UPDATE accounts SET balance = balance + 500 WHERE id = 2;
COMMIT;      -- or ROLLBACK if anything failed
```

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Active: START TRANSACTION
    Active --> Committed: COMMIT
    Active --> RolledBack: ROLLBACK or error
    Committed --> [*]
    RolledBack --> [*]
```

## Interview Questions

> [!question]- What does ACID stand for?
> Atomicity (all or nothing), Consistency (valid state to valid state), Isolation (concurrent transactions don't interfere) and Durability (committed data survives failures).

> [!question]- What is autocommit?
> A mode (MySQL's default) where every statement is automatically committed as its own transaction unless you explicitly start a transaction with START TRANSACTION / BEGIN.

> [!question]- Which MySQL storage engine supports transactions?
> InnoDB (the default). MyISAM doesn't support transactions, row-level locking or foreign keys.

---
[[dbms-226-revoke|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-228-connection-connection-pool-and-commit|Next →]]

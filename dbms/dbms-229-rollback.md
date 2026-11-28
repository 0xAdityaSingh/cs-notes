---
course: DBMS
kind: lesson
module: 21
module_name: "Transactions and Access Control"
order: 229
title: "Rollback"
difficulty: Core
tags: [dbms, dbms-module-21]
status: todo
---
# Rollback

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 21: Transactions and Access Control</span>

> [!abstract] Concept
> `ROLLBACK` **undoes all changes** made in the current transaction since `START TRANSACTION` and ends it. InnoDB uses the **undo log** to restore the previous row versions. Rollback is how applications recover from errors in the middle of a multi-step change.

## Key Points

- Undoes INSERT, UPDATE and DELETE in the transaction; releases its locks.
- **DDL statements** (CREATE, ALTER, DROP, TRUNCATE) cause an **implicit commit** in MySQL and can't be rolled back.
- If a statement fails inside a transaction, MySQL rolls back **that statement**, not the whole transaction (except on deadlock, which rolls back the whole transaction). The app decides whether to ROLLBACK.
- Disconnecting with an open transaction rolls it back.
- Large rollbacks can take as long as the original work (undo must be applied row by row).
- Application pattern: `try { ... COMMIT } catch { ROLLBACK; rethrow }`.

## Example

```sql
START TRANSACTION;
UPDATE accounts SET balance = balance - 500 WHERE id = 1;
UPDATE accounts SET balance = balance + 500 WHERE id = 999;  -- no such account: 0 rows changed
-- the application checks affected rows, sees 0, and aborts:
ROLLBACK;     -- account 1 gets its 500 back
```

```python
conn = pool.connect()
try:
    conn.execute("START TRANSACTION")
    conn.execute("UPDATE accounts SET balance = balance - 500 WHERE id = 1")
    if conn.execute("UPDATE accounts SET balance = balance + 500 WHERE id = 2").rowcount != 1:
        raise ValueError("target account missing")
    conn.execute("COMMIT")
except Exception:
    conn.execute("ROLLBACK")
    raise
```

## Interview Questions

> [!question]- What does ROLLBACK do?
> It reverts every change made by the current transaction (using the undo log), releases the transaction's locks and ends the transaction.

> [!question]- Can you roll back a DROP TABLE in MySQL?
> No. DDL statements cause an implicit commit in MySQL, so they end the current transaction and can't be rolled back.

> [!question]- If one statement in a transaction fails with a duplicate-key error, is the whole transaction rolled back?
> In InnoDB, typically only the failed statement is rolled back; the transaction stays open, and the application must decide whether to ROLLBACK or continue. Deadlocks and lock wait timeouts with innodb_rollback_on_timeout are exceptions.

---
[[dbms-228-connection-connection-pool-and-commit|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-230-savepoint|Next →]]

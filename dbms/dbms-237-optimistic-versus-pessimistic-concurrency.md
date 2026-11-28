---
course: DBMS
kind: lesson
module: 22
module_name: "Transaction Correctness and Concurrency"
order: 237
title: "Optimistic versus pessimistic concurrency"
difficulty: 
tags: [dbms, dbms-module-22]
status: todo
---
# Optimistic versus pessimistic concurrency

<span class="badge topic">DBMS</span> <span class="badge topic">Module 22: Transaction Correctness and Concurrency</span>

> [!abstract] Concept
> **Pessimistic concurrency** assumes conflicts are likely: lock the data **before** using it (`SELECT ... FOR UPDATE`), so others wait. **Optimistic concurrency** assumes conflicts are rare: read without locking, and at write time **check that nobody changed the row** (usually with a **version** column). On conflict, retry.

## Key Points

- **Pessimistic:** `SELECT ... FOR UPDATE` inside a transaction; safe, but holds locks → waiting and possible deadlocks.
- **Optimistic:** `UPDATE ... SET ..., version = version + 1 WHERE id = ? AND version = ?`; 0 rows affected = someone else won → reload and retry.
- Optimistic suits **low contention** and **long user think time** (no locks held while a user edits a form).
- Pessimistic suits **high contention** hot rows (inventory, seat booking) where retries would thrash.
- Optimistic needs no open transaction during the read, so it works across HTTP requests (ETags / `If-Match` follow the same idea).
- JPA/Hibernate `@Version` and many ORMs implement optimistic locking automatically.

## Example

```sql
-- Pessimistic: lock the row, then update
START TRANSACTION;
SELECT stock FROM products WHERE id = 7 FOR UPDATE;   -- others now wait
UPDATE products SET stock = stock - 1 WHERE id = 7;
COMMIT;

-- Optimistic: read version, update only if unchanged
SELECT stock, version FROM products WHERE id = 7;      -- stock 5, version 12
UPDATE products
SET stock = 4, version = version + 1
WHERE id = 7 AND version = 12;
-- affected rows = 1 → success; 0 → someone changed it first, re-read and retry
```

| | Pessimistic | Optimistic |
|---|---|---|
| Conflict assumption | Frequent | Rare |
| Mechanism | Locks (`FOR UPDATE`) | Version / timestamp check |
| On conflict | Wait | Retry |
| Risks | Blocking, deadlocks | Many retries under contention |
| Good for | Hot rows, short transactions | Read-heavy, long edits, web forms |

## Interview Questions

> [!question]- How does optimistic locking with a version column work?
> Read the row and its version; update with WHERE id = ? AND version = ? while incrementing the version. If no row is affected, another transaction updated it first, so reload and retry or report a conflict.

> [!question]- When is pessimistic locking the better choice?
> When contention on the same rows is high (e.g. inventory or seat booking): optimistic would cause many failed attempts and retries, while locks simply queue the transactions.

> [!question]- Why is optimistic concurrency popular for web applications?
> A user may take minutes to edit a form. Holding database locks that long is impractical, while a version check at save time detects conflicting edits without locks.

---
[[dbms-236-isolation-levels-and-mvcc|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-238-wal-undo-and-redo-through-a-crash|Next →]]

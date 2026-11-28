---
course: DBMS
kind: lesson
module: 16
module_name: "Data Modification and Schema Evolution"
order: 197
title: "UPSERT"
difficulty: Core
tags: [dbms, dbms-module-16]
status: todo
---
# UPSERT

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 16: Data Modification and Schema Evolution</span>

> [!abstract] Concept
> An **UPSERT** inserts a row, or **updates it if it already exists** (by primary key or unique key), in a single atomic statement. In MySQL this is `INSERT ... ON DUPLICATE KEY UPDATE`. It avoids the race in "SELECT to check, then INSERT or UPDATE", where two clients can both see "not found" and collide.

## Key Points

- Triggers on a duplicate **PRIMARY KEY or any UNIQUE index**.
- MySQL 8.0.19+: refer to the new values with a row alias: `INSERT ... VALUES (...) AS new ON DUPLICATE KEY UPDATE qty = qty + new.qty`. The older `VALUES(col)` function is deprecated.
- `ROW_COUNT()` returns 1 for an insert, 2 for an update, 0 if the row was unchanged.
- `REPLACE INTO` is different: it **deletes** the old row and inserts a new one (fires delete triggers, resets columns you didn't specify, can cascade foreign keys).
- PostgreSQL / SQLite syntax: `INSERT ... ON CONFLICT (key) DO UPDATE SET col = excluded.col`.
- With multiple unique keys, a row matching **different** existing rows on each key gives unpredictable results; avoid that design.

## Example

```sql
CREATE TABLE inventory (
    product_id INT PRIMARY KEY,
    qty        INT NOT NULL
);
INSERT INTO inventory VALUES (1, 10), (2, 5);

-- receive stock: add to existing, insert new products
INSERT INTO inventory (product_id, qty)
VALUES (1, 3), (3, 7) AS new
ON DUPLICATE KEY UPDATE qty = inventory.qty + new.qty;

SELECT * FROM inventory;
-- (1, 13), (2, 5), (3, 7)
```

```mermaid
flowchart TD
    A["INSERT row"] --> B{"PK or UNIQUE value already exists?"}
    B -->|No| C[Insert new row]
    B -->|Yes| D["Run the ON DUPLICATE KEY UPDATE assignments on the existing row"]
```

## Interview Questions

> [!question]- How do you write an upsert in MySQL?
> INSERT INTO t (cols) VALUES (...) AS new ON DUPLICATE KEY UPDATE col = new.col (MySQL 8.0.19+), or with the older VALUES(col) function. It inserts, or updates the row whose primary or unique key collides.

> [!question]- Why is an upsert better than SELECT then INSERT/UPDATE?
> The check-then-act version has a race: two transactions can both see no row and both insert (one fails), or interleave updates. The upsert is a single atomic statement handled by the storage engine with the right locks.

> [!question]- REPLACE INTO vs ON DUPLICATE KEY UPDATE?
> REPLACE deletes the conflicting row and inserts a new one: columns not supplied revert to defaults, delete triggers fire, ON DELETE CASCADE can remove child rows, and AUTO_INCREMENT ids may change. ON DUPLICATE KEY UPDATE modifies the existing row in place.

---
[[dbms-196-insert|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-198-update|Next →]]

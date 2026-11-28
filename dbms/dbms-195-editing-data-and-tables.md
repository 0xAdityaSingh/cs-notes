---
course: DBMS
kind: lesson
module: 16
module_name: "Data Modification and Schema Evolution"
order: 195
title: "Editing Data and Tables"
difficulty: Core
tags: [dbms, dbms-module-16]
status: todo
---
# Editing Data and Tables

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 16: Data Modification and Schema Evolution</span>

> [!abstract] Concept
> SQL splits into **DML** (change the **rows**: `INSERT`, `UPDATE`, `DELETE`, upserts) and **DDL** (change the **structure**: `CREATE`, `ALTER`, `DROP`, `TRUNCATE`). This module covers both: how to add, change and remove data safely, and how to evolve a table's schema while the application keeps running.

## Key Points

- DML is **transactional** in InnoDB: it can be rolled back until `COMMIT`.
- DDL in MySQL causes an **implicit commit**; it can't be rolled back.
- Always run `UPDATE`/`DELETE` with a `WHERE`; test it first as a `SELECT` with the same `WHERE`.
- `ROW_COUNT()` tells you how many rows the last DML statement affected.
- Large modifications should run in **batches** (e.g. `LIMIT 1000` in a loop) to avoid long locks and huge undo logs.
- Schema changes on big tables use **online DDL** (`ALGORITHM=INSTANT/INPLACE`) or tools like gh-ost / pt-online-schema-change.

## Example

```mermaid
flowchart LR
    subgraph DML[DML: change rows]
        I[INSERT] --- U[UPDATE] --- DEL[DELETE] --- UP["UPSERT: INSERT ... ON DUPLICATE KEY UPDATE"]
    end
    subgraph DDL[DDL: change structure]
        C[CREATE] --- A[ALTER] --- T[TRUNCATE] --- DR[DROP]
    end
```

Safe-update habit:
```sql
-- 1. preview
SELECT * FROM orders WHERE status = 'PENDING' AND created_at < '2024-01-01';
-- 2. change, inside a transaction
START TRANSACTION;
UPDATE orders SET status = 'EXPIRED'
WHERE status = 'PENDING' AND created_at < '2024-01-01';
SELECT ROW_COUNT();   -- matches the preview?
COMMIT;               -- or ROLLBACK
```

## Interview Questions

> [!question]- Which SQL statements are DML and which are DDL?
> DML: INSERT, UPDATE, DELETE (and upsert variants like INSERT ... ON DUPLICATE KEY UPDATE, REPLACE). DDL: CREATE, ALTER, DROP, TRUNCATE, RENAME.

> [!question]- Can you roll back an ALTER TABLE in MySQL?
> No. DDL statements cause an implicit commit in MySQL, so they end the current transaction and can't be rolled back (MySQL 8's atomic DDL only guarantees the statement itself fully succeeds or fully fails).

> [!question]- How do you delete millions of rows without hurting production?
> Delete in small batches (e.g. DELETE ... WHERE ... LIMIT 5000 in a loop with short pauses), committing each batch, so locks are short, undo logs stay small and replicas keep up. For whole tables or partitions, use TRUNCATE or DROP PARTITION instead.

---
[[dbms-194-joins-division-and-equivalent-expressions|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-196-insert|Next →]]

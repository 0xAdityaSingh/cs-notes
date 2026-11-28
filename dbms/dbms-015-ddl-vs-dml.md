---
course: DBMS
kind: lesson
module: 2
module_name: "Core Foundations"
order: 15
title: "DDL vs DML"
difficulty: Core
tags: [dbms, dbms-module-2]
status: todo
---
# DDL vs DML

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 2: Core Foundations</span>

> [!abstract] Concept
> **DDL (Data Definition Language)** commands define and change the **structure** of the database: tables, indexes, views. **DML (Data Manipulation Language)** commands work with the **data inside** those structures. In MySQL, DDL statements cause an **implicit commit** and generally can't be rolled back, while DML runs inside transactions.

## Key Points

- **DDL:** `CREATE`, `ALTER`, `DROP`, `TRUNCATE`, `RENAME`.
- **DML:** `INSERT`, `UPDATE`, `DELETE`, `MERGE`/upsert (and `SELECT` is often grouped here as DQL).
- **DCL:** `GRANT`, `REVOKE`. **TCL:** `COMMIT`, `ROLLBACK`, `SAVEPOINT`.
- DDL implicitly commits any open transaction in MySQL.
- DML changes can be undone with `ROLLBACK` before `COMMIT`.
- `TRUNCATE` is DDL (drops and recreates the table storage), unlike `DELETE` which is DML.

## Example

| | DDL | DML |
|---|---|---|
| Acts on | Structure (schema) | Data (rows) |
| Examples | CREATE, ALTER, DROP, TRUNCATE | INSERT, UPDATE, DELETE |
| Transactional in MySQL | No (implicit commit) | Yes |
| Fires triggers | No | Yes (row triggers) |

```sql
START TRANSACTION;
DELETE FROM orders WHERE status = 'test';
ROLLBACK;                -- the deleted rows are back

START TRANSACTION;
INSERT INTO logs VALUES (1, 'x');
CREATE TABLE tmp (id INT);   -- implicit COMMIT: the INSERT is now permanent
ROLLBACK;                    -- too late for the INSERT
```

## Interview Questions

> [!question]- Difference between DDL and DML?
> DDL defines or changes database structure (CREATE, ALTER, DROP, TRUNCATE); DML reads or modifies the data inside tables (INSERT, UPDATE, DELETE, SELECT).

> [!question]- Can you roll back a DROP TABLE in MySQL?
> No. DDL causes an implicit commit and isn't transactional in MySQL (PostgreSQL, by contrast, supports transactional DDL).

> [!question]- Is TRUNCATE DDL or DML?
> DDL. It removes all rows by recreating the table's storage, resets AUTO_INCREMENT, doesn't fire DELETE triggers and can't be rolled back in MySQL.

---
[[dbms-014-null-vs-0-vs-empty-string|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-016-query-lifecycle|Next →]]

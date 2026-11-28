---
course: DBMS
kind: lesson
module: 16
module_name: "Data Modification and Schema Evolution"
order: 199
title: "DELETE"
difficulty: Basic
tags: [dbms, dbms-module-16]
status: todo
---
# DELETE

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 16: Data Modification and Schema Evolution</span>

> [!abstract] Concept
> `DELETE` removes rows that match the `WHERE` clause. It's DML: each deleted row is logged (undo + redo), triggers fire, foreign-key actions apply, and the whole thing can be rolled back. Space is freed **inside** the table's pages for reuse, not returned to the operating system.

## Key Points

- `DELETE FROM t WHERE ...`; no WHERE deletes **all** rows (one by one, slowly).
- **Multi-table delete:** `DELETE o FROM orders o JOIN customers c ON ... WHERE c.status = 'BANNED'`.
- Foreign keys: `ON DELETE CASCADE` removes child rows, `RESTRICT` / `NO ACTION` blocks the delete, `SET NULL` clears the reference.
- Large deletes: batch with `LIMIT` to keep transactions and locks short.
- Deleted space is reused by InnoDB; `OPTIMIZE TABLE` rebuilds the table to reclaim it.
- **Soft delete** (`deleted_at` column) keeps history and allows undo, at the cost of filtering everywhere.

## Example

```sql
-- delete orders of banned customers (multi-table)
DELETE o
FROM orders o
JOIN customers c ON c.id = o.customer_id
WHERE c.status = 'BANNED';

-- delete duplicates, keeping the lowest id per email
DELETE u1
FROM users u1
JOIN users u2 ON u1.email = u2.email AND u1.id > u2.id;

-- batch purge of old logs (repeat until ROW_COUNT() = 0)
DELETE FROM app_logs
WHERE created_at < NOW() - INTERVAL 90 DAY
ORDER BY id
LIMIT 5000;
```

```mermaid
flowchart LR
    A[DELETE parent row] --> B{"FK action on child"}
    B -->|CASCADE| C[Child rows deleted too]
    B -->|SET NULL| D[Child FK set to NULL]
    B -->|"RESTRICT / NO ACTION"| E[Error: delete refused]
```

## Interview Questions

> [!question]- How do you delete duplicate rows keeping one copy?
> Self-join the table on the duplicate columns and delete the rows with the larger id: DELETE u1 FROM users u1 JOIN users u2 ON u1.email = u2.email AND u1.id > u2.id. Or use ROW_NUMBER() in a CTE and delete rows with rn > 1.

> [!question]- Does DELETE free disk space in InnoDB?
> Not to the OS. The freed space inside pages is marked reusable for new rows; the .ibd file stays the same size until you rebuild the table (OPTIMIZE TABLE or ALTER TABLE ... ENGINE=InnoDB).

> [!question]- Hard delete vs soft delete?
> A hard delete removes the row. A soft delete sets a flag or deleted_at timestamp: it keeps history, allows undo and preserves references, but every query must filter deleted rows, unique constraints get trickier, and the table keeps growing.

---
[[dbms-198-update|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-200-alter|Next →]]

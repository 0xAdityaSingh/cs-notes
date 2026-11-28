---
course: DBMS
kind: lesson
module: 16
module_name: "Data Modification and Schema Evolution"
order: 201
title: "TRUNCATE"
difficulty: Basic
tags: [dbms, dbms-module-16]
status: todo
---
# TRUNCATE

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 16: Data Modification and Schema Evolution</span>

> [!abstract] Concept
> `TRUNCATE TABLE` removes **all rows** from a table by dropping and recreating it internally, instead of deleting rows one by one. It's very fast, resets `AUTO_INCREMENT`, and gives space back, but it's **DDL**: it commits implicitly, can't be rolled back, and doesn't fire delete triggers.

## Key Points

- No `WHERE`: it's always all rows.
- InnoDB implements it as drop + recreate, so cost doesn't grow with row count.
- Resets the `AUTO_INCREMENT` counter to its start value.
- Fails if another table has a **foreign key referencing** it (even if no child rows exist).
- No `ON DELETE` triggers fire; nothing is written to the undo log per row.
- Needs the `DROP` privilege; implicit commit.
- Typical use: clearing staging tables, test data, temporary import tables.

## Example

```sql
CREATE TABLE staging_import (
    id INT AUTO_INCREMENT PRIMARY KEY,
    payload JSON
);
INSERT INTO staging_import (payload) VALUES ('{}'), ('{}'), ('{}');

TRUNCATE TABLE staging_import;          -- instant, regardless of size

INSERT INTO staging_import (payload) VALUES ('{}');
SELECT id FROM staging_import;          -- 1 (counter was reset)

-- parent of a foreign key: TRUNCATE is refused
-- TRUNCATE TABLE customers;  -- ERROR 1701: Cannot truncate a table referenced in a foreign key constraint
```

## Interview Questions

> [!question]- Why is TRUNCATE faster than DELETE without WHERE?
> DELETE removes rows one at a time, writing undo and redo for each and firing triggers. TRUNCATE drops and recreates the table (or its data file), which takes roughly constant time regardless of the number of rows.

> [!question]- Can you roll back a TRUNCATE in MySQL?
> No. It's DDL and causes an implicit commit.

> [!question]- Why might TRUNCATE fail when DELETE works?
> TRUNCATE refuses on a table referenced by a foreign key from another table. DELETE checks the foreign keys row by row, so it succeeds when no child rows reference the deleted ones.

---
[[dbms-200-alter|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-202-delete-vs-truncate-vs-drop|Next →]]

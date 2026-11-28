---
course: DBMS
kind: lesson
module: 16
module_name: "Data Modification and Schema Evolution"
order: 196
title: "INSERT"
difficulty: Basic
tags: [dbms, dbms-module-16]
status: todo
---
# INSERT

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 16: Data Modification and Schema Evolution</span>

> [!abstract] Concept
> `INSERT` adds new rows to a table. You can insert one row, **many rows in one statement**, or the result of a `SELECT`. Columns you don't list get their **default** value (or `NULL`); constraints (primary key, unique, foreign key, NOT NULL, CHECK) are verified for every row.

## Key Points

- Always list the columns: `INSERT INTO t (a, b) VALUES (...)`, so the statement survives column reordering.
- **Multi-row insert** `VALUES (...), (...), (...)` is much faster than many single inserts (fewer round trips, one commit).
- `INSERT INTO t (...) SELECT ...` copies data between tables.
- `AUTO_INCREMENT` columns are filled automatically; `LAST_INSERT_ID()` returns the generated id (for a multi-row insert, the **first** one).
- `INSERT IGNORE` turns errors like duplicate keys into warnings and skips the row; use with care, it hides problems.
- Bulk loading: `LOAD DATA INFILE` is the fastest way to import large files.

## Example

```sql
CREATE TABLE users (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    email      VARCHAR(100) NOT NULL UNIQUE,
    name       VARCHAR(50)  NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- single row (created_at gets its default)
INSERT INTO users (email, name) VALUES ('asha@x.com', 'Asha');

-- multi-row
INSERT INTO users (email, name) VALUES
    ('ravi@x.com', 'Ravi'),
    ('meera@x.com', 'Meera');

SELECT LAST_INSERT_ID();   -- id of 'ravi@x.com' (first row of the last insert)

-- from a query
INSERT INTO archived_users (id, email, name)
SELECT id, email, name FROM users WHERE created_at < '2023-01-01';

-- duplicate email: error 1062, nothing inserted
INSERT INTO users (email, name) VALUES ('asha@x.com', 'Another Asha');
```

## Interview Questions

> [!question]- Why list column names in an INSERT?
> It makes the statement independent of column order, works when the table gains new columns with defaults, and documents intent. Without it you must supply every column in table order.

> [!question]- What does LAST_INSERT_ID() return after a multi-row insert?
> The AUTO_INCREMENT value generated for the first row of that insert, per connection. The following rows usually get consecutive ids, but that's only guaranteed with certain auto-increment lock modes.

> [!question]- INSERT IGNORE vs INSERT ... ON DUPLICATE KEY UPDATE?
> INSERT IGNORE silently skips rows that would cause errors (like duplicate keys) and keeps the old row. ON DUPLICATE KEY UPDATE updates the existing row instead. IGNORE also downgrades other errors, which can hide data problems.

---
[[dbms-195-editing-data-and-tables|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-197-upsert|Next →]]

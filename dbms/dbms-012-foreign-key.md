---
course: DBMS
kind: lesson
module: 2
module_name: "Core Foundations"
order: 12
title: "Foreign Key"
difficulty: Basic
tags: [dbms, dbms-module-2]
status: todo
---
# Foreign Key

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 2: Core Foundations</span>

> [!abstract] Concept
> A **foreign key (FK)** is a column in one table that refers to the **primary key (or a unique key) of another table**. The database enforces **referential integrity**: you can't insert a child row pointing to a parent that doesn't exist, and you choose what happens to children when a parent is deleted or updated.

## Key Points

- Child table holds the FK; parent table holds the referenced key.
- Referential actions: `RESTRICT` / `NO ACTION` (default, block), `CASCADE` (delete/update children too), `SET NULL`, `SET DEFAULT` (not supported by InnoDB).
- FK columns should be **indexed** (InnoDB creates an index automatically if missing).
- FK and referenced columns must have **compatible types**.
- A FK can be `NULL` (an optional relationship) unless declared `NOT NULL`.
- Self-referencing FKs model hierarchies (employee → manager).

## Example

```sql
CREATE TABLE departments (
    id   INT PRIMARY KEY,
    name VARCHAR(50) NOT NULL
);

CREATE TABLE employees (
    id      INT PRIMARY KEY,
    name    VARCHAR(50),
    dept_id INT,
    manager_id INT,
    FOREIGN KEY (dept_id) REFERENCES departments(id)
        ON DELETE SET NULL ON UPDATE CASCADE,
    FOREIGN KEY (manager_id) REFERENCES employees(id)
);

INSERT INTO employees VALUES (1, 'Asha', 99, NULL);
-- ERROR 1452: Cannot add or update a child row: a foreign key constraint fails
```

```mermaid
erDiagram
    DEPARTMENTS ||--o{ EMPLOYEES : employs
    EMPLOYEES |o--o{ EMPLOYEES : manages
```

## Interview Questions

> [!question]- What is referential integrity?
> The guarantee that every foreign key value matches an existing row in the referenced table (or is NULL), so there are no orphan references.

> [!question]- Explain ON DELETE CASCADE vs ON DELETE SET NULL.
> CASCADE deletes the child rows when the parent is deleted; SET NULL keeps the child rows but sets their foreign key to NULL.

> [!question]- Can a foreign key reference the same table?
> Yes, a self-referencing foreign key, e.g. employees.manager_id referencing employees.id, models hierarchies.

---
[[dbms-011-primary-key|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-013-constraints-in-sql|Next →]]

---
course: DBMS
kind: lesson
module: 2
module_name: "Core Foundations"
order: 13
title: "Constraints in SQL"
difficulty: Basic
tags: [dbms, dbms-module-2]
status: todo
---
# Constraints in SQL

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 2: Core Foundations</span>

> [!abstract] Concept
> **Constraints** are rules the database enforces on data, so invalid data can't get in no matter which application writes it. MySQL supports `NOT NULL`, `UNIQUE`, `PRIMARY KEY`, `FOREIGN KEY`, `CHECK` and `DEFAULT`.

## Key Points

- `NOT NULL`: the column must have a value.
- `UNIQUE`: no two rows share a value (multiple NULLs are allowed in MySQL).
- `PRIMARY KEY`: unique + not null, one per table.
- `FOREIGN KEY`: values must exist in the referenced table.
- `CHECK (expr)`: the row must satisfy a condition (enforced since MySQL 8.0.16).
- `DEFAULT`: value used when none is supplied. Constraints can be named (`CONSTRAINT chk_age CHECK (...)`) to make errors and later changes clearer.

## Example

```sql
CREATE TABLE accounts (
    id       INT AUTO_INCREMENT PRIMARY KEY,
    email    VARCHAR(120) NOT NULL,
    balance  DECIMAL(12, 2) NOT NULL DEFAULT 0,
    status   VARCHAR(10) NOT NULL DEFAULT 'active',
    CONSTRAINT uq_email UNIQUE (email),
    CONSTRAINT chk_balance CHECK (balance >= 0),
    CONSTRAINT chk_status CHECK (status IN ('active', 'frozen', 'closed'))
);

INSERT INTO accounts (email, balance) VALUES ('a@x.com', -50);
-- ERROR 3819: Check constraint 'chk_balance' is violated.

ALTER TABLE accounts DROP CHECK chk_status;
```

## Interview Questions

> [!question]- Why enforce rules with constraints instead of only in application code?
> Constraints apply to every writer (all services, scripts, manual fixes) and can't be bypassed by a bug in one code path; they also document the data rules in the schema.

> [!question]- Can a UNIQUE column contain multiple NULLs?
> In MySQL (and the SQL standard), yes: NULL is not equal to NULL, so several rows can have NULL in a UNIQUE column. SQL Server is an exception, allowing only one.

> [!question]- Did older MySQL versions enforce CHECK constraints?
> No. Before 8.0.16, CHECK was parsed but ignored. From 8.0.16 onward it's enforced.

---
[[dbms-012-foreign-key|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-014-null-vs-0-vs-empty-string|Next →]]

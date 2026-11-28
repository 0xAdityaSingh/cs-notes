---
course: DBMS
kind: lesson
module: 2
module_name: "Core Foundations"
order: 10
title: "Creating and Managing Tables in SQL"
difficulty: Basic
tags: [dbms, dbms-module-2]
status: todo
---
# Creating and Managing Tables in SQL

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 2: Core Foundations</span>

> [!abstract] Concept
> `CREATE TABLE` defines a table's columns, types and constraints. Once a table exists you can inspect it (`DESCRIBE`, `SHOW CREATE TABLE`), change its structure (`ALTER TABLE`), rename it, empty it (`TRUNCATE`) or remove it (`DROP TABLE`).

## Key Points

- `CREATE TABLE IF NOT EXISTS` avoids an error if it already exists.
- `AUTO_INCREMENT` generates increasing ids for a primary key.
- `DESCRIBE t;` / `SHOW COLUMNS FROM t;` list columns; `SHOW CREATE TABLE t;` prints the full DDL.
- `ALTER TABLE` adds, drops, modifies or renames columns and constraints.
- `CREATE TABLE new LIKE old;` copies the structure; `CREATE TABLE new AS SELECT ...` copies data (without keys).
- Table option `ENGINE=InnoDB` is the default in MySQL 8.

## Example

```sql
CREATE TABLE IF NOT EXISTS employees (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    name       VARCHAR(60) NOT NULL,
    email      VARCHAR(120) UNIQUE,
    salary     DECIMAL(10, 2) CHECK (salary > 0),
    dept_id    INT,
    hired_on   DATE DEFAULT (CURRENT_DATE)
) ENGINE = InnoDB;

DESCRIBE employees;
ALTER TABLE employees ADD COLUMN phone VARCHAR(15) AFTER email;
ALTER TABLE employees MODIFY name VARCHAR(100) NOT NULL;
RENAME TABLE employees TO staff;
DROP TABLE IF EXISTS staff;
```

## Interview Questions

> [!question]- How do you see the full definition of an existing table?
> SHOW CREATE TABLE table_name; prints the complete CREATE TABLE statement, including indexes, constraints and engine.

> [!question]- What does AUTO_INCREMENT do?
> It automatically assigns the next integer value to the column when a row is inserted without one; typically used for surrogate primary keys.

> [!question]- What does CREATE TABLE ... AS SELECT copy?
> The column definitions inferred from the query and the data, but not the indexes, primary key, foreign keys or AUTO_INCREMENT settings.

---
[[dbms-009-sql-data-types|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-011-primary-key|Next →]]

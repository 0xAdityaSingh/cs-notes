---
course: DBMS
kind: lesson
module: 2
module_name: "Core Foundations"
order: 8
title: "Working with Databases in SQL"
difficulty: Basic
tags: [dbms, dbms-module-2]
status: todo
---
# Working with Databases in SQL

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 2: Core Foundations</span>

> [!abstract] Concept
> Before creating tables you create a **database** to hold them, then select it with `USE`. MySQL provides commands to list, create, switch between and drop databases, and every database has a default **character set** and **collation** that control how text is stored and compared.

## Key Points

- `CREATE DATABASE shop;` / `CREATE DATABASE IF NOT EXISTS shop;`
- `SHOW DATABASES;` lists them; `USE shop;` makes it the default for later statements.
- `SELECT DATABASE();` shows the current one.
- `DROP DATABASE shop;` permanently deletes it and **all its tables**.
- Use `utf8mb4` (full Unicode, including emoji) with a collation like `utf8mb4_0900_ai_ci` (the MySQL 8 default).
- System databases: `mysql`, `information_schema`, `performance_schema`, `sys`: don't modify them.

## Example

```sql
CREATE DATABASE IF NOT EXISTS shop
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_0900_ai_ci;

SHOW DATABASES;
USE shop;
SELECT DATABASE();        -- shop

-- refer to a table in another database without switching
SELECT * FROM inventory.products LIMIT 5;

DROP DATABASE IF EXISTS old_shop;   -- irreversible
```

## Interview Questions

> [!question]- What does USE do?
> It sets the default database for the session, so unqualified table names refer to tables in that database.

> [!question]- What's the difference between utf8 and utf8mb4 in MySQL?
> MySQL's old utf8 (utf8mb3) stores at most 3 bytes per character and can't store characters like emoji; utf8mb4 is real UTF-8 with up to 4 bytes and is the recommended default.

> [!question]- What is a collation?
> A set of rules for comparing and sorting characters, e.g. case-insensitive (ci) and accent-insensitive (ai) comparison.

---
[[dbms-007-sql-basics-and-commands|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-009-sql-data-types|Next →]]

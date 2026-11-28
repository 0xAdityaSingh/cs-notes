---
course: DBMS
kind: lesson
module: 2
module_name: "Core Foundations"
order: 7
title: "SQL Basics and Commands"
difficulty: Basic
tags: [dbms, dbms-module-2]
status: todo
---
# SQL Basics and Commands

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 2: Core Foundations</span>

> [!abstract] Concept
> SQL statements are made of **keywords** (`SELECT`, `FROM`, `WHERE`), **identifiers** (table and column names), **literals** (`'Pune'`, `80`) and **operators**. Statements end with a semicolon. Keywords are case-insensitive, and whitespace doesn't matter, but writing keywords in uppercase keeps queries readable.

## Key Points

- Basic query shape: `SELECT columns FROM table WHERE condition ORDER BY column;`
- Strings in **single quotes** `'text'`; identifiers can be quoted with backticks `` `order` ``.
- Comments: `-- line`, `# line` (MySQL) and `/* block */`.
- Keywords are case-insensitive; table-name case sensitivity depends on the OS / `lower_case_table_names`.
- Common commands: `CREATE`, `INSERT`, `SELECT`, `UPDATE`, `DELETE`, `DROP`.
- `SELECT *` is fine for exploring, but name the columns in real code.

## Example

```sql
CREATE TABLE students (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    city VARCHAR(30),
    marks INT
);

INSERT INTO students VALUES
  (1, 'Asha', 'Pune', 88), (2, 'Ravi', 'Delhi', 72),
  (3, 'Meera', 'Pune', 95), (4, 'Karan', 'Mumbai', 64);

SELECT city, COUNT(*) AS students
FROM students
GROUP BY city
ORDER BY city;
```

| city | students |
|---|---|
| Delhi | 1 |
| Mumbai | 1 |
| Pune | 2 |

## Interview Questions

> [!question]- Are SQL keywords case-sensitive?
> No, SELECT and select are the same. Identifiers may be case-sensitive depending on the database and OS (in MySQL, table names on Linux are case-sensitive by default).

> [!question]- How do you use a reserved word as a column name in MySQL?
> Quote it with backticks, e.g. `order`, or better, choose a non-reserved name.

> [!question]- Why avoid SELECT * in application code?
> It fetches unneeded columns (more I/O and network), breaks when columns are added or reordered, and can prevent index-only scans.

---
[[dbms-006-database-table-basics|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-008-working-with-databases-in-sql|Next →]]

---
course: DBMS
kind: lesson
module: 1
module_name: "Getting Started"
order: 1
title: "Introduction to SQL"
difficulty: Basic
tags: [dbms, dbms-module-1]
status: todo
---
# Introduction to SQL

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 1: Getting Started</span>

> [!abstract] Concept
> **SQL (Structured Query Language)** is the standard language for working with **relational databases**. You use it to define tables, insert and change data, and ask questions of the data. SQL is **declarative**: you describe *what* result you want, and the database engine works out *how* to get it.

## Key Points

- Pronounced "S-Q-L" or "sequel"; standardised by ANSI/ISO, with vendor dialects (MySQL, PostgreSQL, SQL Server, Oracle, SQLite).
- Works on **tables**: rows (records) and columns (attributes).
- Declarative: no loops or pointers; the **query optimizer** chooses the execution plan.
- Sub-languages: **DDL** (define structure), **DML** (change data), **DQL** (query), **DCL** (permissions), **TCL** (transactions).
- Core statements: `SELECT`, `INSERT`, `UPDATE`, `DELETE`, `CREATE`, `ALTER`, `DROP`.
- This course uses **MySQL 8** syntax; most of it carries over to other databases.

## Example

```sql
-- Ask a question: which students from Pune scored above 80?
SELECT name, marks
FROM students
WHERE city = 'Pune' AND marks > 80
ORDER BY marks DESC;
```

| name | marks |
|---|---|
| Meera | 95 |
| Asha | 88 |

## Interview Questions

> [!question]- What is SQL?
> A declarative language for defining, manipulating, querying and controlling access to data in relational databases.

> [!question]- What does it mean that SQL is declarative?
> You state the result you want (which rows and columns, filtered and sorted how), not the steps to compute it. The database's optimizer decides the access paths and algorithms.

> [!question]- Name the main categories of SQL commands.
> DDL (CREATE, ALTER, DROP, TRUNCATE), DML (INSERT, UPDATE, DELETE), DQL (SELECT), DCL (GRANT, REVOKE) and TCL (COMMIT, ROLLBACK, SAVEPOINT).

---
[[00-dbms-index|DBMS]] · [[dbms-002-why-sql-exists|Next →]]

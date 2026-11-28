---
course: DBMS
kind: lesson
module: 2
module_name: "Core Foundations"
order: 6
title: "Database & Table Basics"
difficulty: Basic
tags: [dbms, dbms-module-2]
status: todo
---
# Database & Table Basics

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 2: Core Foundations</span>

> [!abstract] Concept
> A MySQL **server** holds many **databases** (also called schemas). Each database holds **tables**. A table is a set of **rows** (records), and every row has the same **columns** (fields), each with a name and data type. A column or set of columns that uniquely identifies a row is a **key**.

## Key Points

- Hierarchy: server → database (schema) → table → row → column value.
- In MySQL, `DATABASE` and `SCHEMA` are synonyms.
- Each column has a **data type** that restricts what can be stored.
- Rows have no inherent order; use `ORDER BY` when order matters.
- A **primary key** uniquely identifies each row.
- Related tables are linked by **foreign keys**.

## Example

```mermaid
erDiagram
    CUSTOMERS ||--o{ ORDERS : places
    CUSTOMERS {
        int id PK
        varchar name
        varchar city
    }
    ORDERS {
        int id PK
        int customer_id FK
        decimal amount
        date order_date
    }
```

`customers` table:

| id | name | city |
|---|---|---|
| 1 | Asha | Pune |
| 2 | Ravi | Delhi |

## Interview Questions

> [!question]- What is the difference between a row and a column?
> A column is an attribute defined for every record, with a name and type; a row is one record holding a value for each column.

> [!question]- Are SCHEMA and DATABASE the same in MySQL?
> Yes. In MySQL, CREATE SCHEMA is a synonym for CREATE DATABASE. In other systems like PostgreSQL, a schema is a namespace inside a database.

> [!question]- Do rows in a table have an order?
> No. A relational table is a set; without ORDER BY the database may return rows in any order.

---
[[dbms-005-installation-and-tools|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-007-sql-basics-and-commands|Next →]]

---
course: DBMS
kind: lesson
module: 2
module_name: "Core Foundations"
order: 9
title: "SQL Data Types"
difficulty: Basic
tags: [dbms, dbms-module-2]
status: todo
---
# SQL Data Types

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 2: Core Foundations</span>

> [!abstract] Concept
> Every column has a **data type** that decides what values it can hold, how much space it uses and how it compares and sorts. Choosing the smallest correct type saves storage and memory and makes indexes faster.

## Key Points

- **Integers:** `TINYINT` (1 B), `SMALLINT` (2 B), `MEDIUMINT` (3 B), `INT` (4 B), `BIGINT` (8 B); `UNSIGNED` doubles the positive range.
- **Exact decimals:** `DECIMAL(p, s)` for money (never `FLOAT`).
- **Approximate:** `FLOAT`, `DOUBLE` for scientific values.
- **Strings:** `CHAR(n)` fixed length, `VARCHAR(n)` variable length, `TEXT` for long text; `ENUM` for a fixed set.
- **Date/time:** `DATE`, `TIME`, `DATETIME` (no time zone), `TIMESTAMP` (stored in UTC, range 1970–2038), `YEAR`.
- **Other:** `BOOLEAN` (alias of `TINYINT(1)`), `JSON`, `BLOB` for binary data.

## Example

```sql
CREATE TABLE products (
    id          INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    sku         CHAR(8)        NOT NULL,      -- always 8 characters
    name        VARCHAR(100)   NOT NULL,
    price       DECIMAL(10, 2) NOT NULL,      -- up to 99,999,999.99, exact
    in_stock    BOOLEAN        DEFAULT TRUE,
    category    ENUM('book', 'toy', 'food'),
    attributes  JSON,
    created_at  DATETIME       DEFAULT CURRENT_TIMESTAMP
);
```

| Need | Use | Avoid |
|---|---|---|
| Money | `DECIMAL(10,2)` | `FLOAT` (rounding errors) |
| Age | `TINYINT UNSIGNED` | `INT` (wastes space) |
| Phone number | `VARCHAR(15)` | `INT` (loses leading zeros, '+') |
| Country code | `CHAR(2)` | `VARCHAR(255)` |

## Interview Questions

> [!question]- CHAR vs VARCHAR?
> CHAR(n) always uses n characters (padded with spaces), good for fixed-length codes. VARCHAR(n) stores only the actual length plus 1–2 bytes, good for variable-length text.

> [!question]- Why use DECIMAL instead of FLOAT for money?
> FLOAT and DOUBLE are binary approximations, so values like 0.1 can't be stored exactly and sums drift. DECIMAL stores exact base-10 values.

> [!question]- DATETIME vs TIMESTAMP?
> DATETIME stores the date and time as given, with no time-zone conversion, range year 1000–9999. TIMESTAMP is converted to UTC for storage and back to the session time zone on read, and its range ends in 2038.

---
[[dbms-008-working-with-databases-in-sql|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-010-creating-and-managing-tables-in-sql|Next →]]

---
course: DBMS
kind: lesson
module: 2
module_name: "Core Foundations"
order: 11
title: "Primary Key"
difficulty: Basic
tags: [dbms, dbms-module-2]
status: todo
---
# Primary Key

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 2: Core Foundations</span>

> [!abstract] Concept
> A **primary key (PK)** is a column, or set of columns, whose values **uniquely identify every row**. It can't contain `NULL` and a table has **at most one**. In InnoDB the primary key is also the **clustered index**: the table's rows are physically stored in primary key order.

## Key Points

- PK = `UNIQUE` + `NOT NULL`; only one per table.
- Can be **single-column** or **composite** (multiple columns together).
- **Surrogate key:** a meaningless generated id (`AUTO_INCREMENT`, UUID). **Natural key:** a real-world identifier (ISBN, email).
- Good PKs are **short, stable (never change) and ever-increasing** (good for InnoDB's clustered index).
- Random UUIDs as PK cause page splits and a large index; prefer `BIGINT AUTO_INCREMENT` or ordered UUIDs (UUIDv7).
- Every secondary index stores the PK value, so a large PK makes every index larger.

## Example

```sql
-- single-column surrogate key
CREATE TABLE users (
    id    BIGINT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(120) NOT NULL UNIQUE
);

-- composite key: one row per (student, course)
CREATE TABLE enrollments (
    student_id INT,
    course_id  INT,
    enrolled_on DATE,
    PRIMARY KEY (student_id, course_id)
);

INSERT INTO enrollments VALUES (1, 10, '2025-01-05');
INSERT INTO enrollments VALUES (1, 10, '2025-02-01');  -- ERROR 1062: Duplicate entry '1-10'
```

## Interview Questions

> [!question]- What are the properties of a primary key?
> Values are unique across rows, never NULL, and there is only one primary key per table (though it may span several columns).

> [!question]- Surrogate vs natural key?
> A natural key is a real-world attribute that's already unique (ISBN, PAN number). A surrogate key is an artificial id with no business meaning (AUTO_INCREMENT). Surrogates are stable and compact; natural keys can change or be long.

> [!question]- Why can a random UUID primary key hurt InnoDB performance?
> InnoDB clusters rows by PK. Random values insert into random positions of the B+ tree, causing page splits, fragmentation and poor cache use, and the 16-byte key enlarges every secondary index.

---
[[dbms-010-creating-and-managing-tables-in-sql|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-012-foreign-key|Next →]]

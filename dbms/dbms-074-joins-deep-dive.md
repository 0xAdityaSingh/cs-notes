---
course: DBMS
kind: lesson
module: 9
module_name: "SQL Joins"
order: 74
title: "Joins Deep Dive"
difficulty: Core
tags: [dbms, dbms-module-9]
status: todo
---
# Joins Deep Dive

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Concept
> A **join** combines rows from two tables **side by side** by matching them on a condition, usually a foreign key equal to a primary key. The join **type** decides what happens to rows that **don't** find a match: dropped (`INNER`), kept from the left (`LEFT`), kept from the right (`RIGHT`), kept from both (`FULL`), or every row paired with every row (`CROSS`).

## Key Points

- **INNER JOIN:** only matching rows.
- **LEFT JOIN:** all left rows; right columns are `NULL` where there's no match.
- **RIGHT JOIN:** all right rows; left columns are `NULL` where there's no match.
- **FULL OUTER JOIN:** all rows from both sides (MySQL doesn't support it; emulate with `UNION`).
- **CROSS JOIN:** every combination (m × n rows); **SELF JOIN:** a table joined to itself.
- The join condition goes in `ON`; filters on the result go in `WHERE`. For outer joins, the placement changes the answer.
- Use **table aliases** (`e`, `d`) and qualify columns to avoid ambiguity.

## Example

`employees`

| emp_id | name | dept_id | manager_id |
|---|---|---|---|
| 1 | Asha | 10 | NULL |
| 2 | Ravi | 20 | 1 |
| 3 | Meera | NULL | 1 |
| 4 | John | 30 | 2 |

`departments`

| dept_id | dept_name |
|---|---|
| 10 | Engineering |
| 20 | Sales |
| 40 | HR |

Meera has no department, John's department (30) doesn't exist, and nobody works in HR (40).

Joining `employees e` to `departments d` `ON e.dept_id = d.dept_id`:

| Join type | Rows | What's kept |
|---|---|---|
| INNER | 2 | Asha–Engineering, Ravi–Sales |
| LEFT | 4 | + Meera, John with NULL department |
| RIGHT | 3 | + HR with NULL employee |
| FULL OUTER | 5 | everything from both sides |
| CROSS | 12 | 4 employees × 3 departments |

```mermaid
flowchart TD
    J{"Row has a match?"} -->|yes| M["Kept by every join type"]
    J -->|"no, left-side row"| L["Kept by LEFT and FULL, right columns NULL"]
    J -->|"no, right-side row"| R["Kept by RIGHT and FULL, left columns NULL"]
```

## Interview Questions

> [!question]- What is a join?
> An operation that combines columns from two tables into one result by pairing rows that satisfy a join condition, typically matching a foreign key to a primary key.

> [!question]- Name the main join types and what they keep.
> INNER keeps only matches; LEFT keeps all left rows; RIGHT keeps all right rows; FULL OUTER keeps all rows from both; CROSS returns every combination.

> [!question]- How many rows does a CROSS JOIN of 4 and 3 rows return?
> 12 (4 × 3).

---
[[dbms-073-reshape-products-data|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-075-right-join|Next →]]

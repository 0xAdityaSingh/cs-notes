---
course: DBMS
kind: lesson
module: 9
module_name: "SQL Joins"
order: 75
title: "RIGHT JOIN"
difficulty: Core
tags: [dbms, dbms-module-9]
status: todo
---
# RIGHT JOIN

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Concept
> A **RIGHT JOIN** (`RIGHT OUTER JOIN`) returns **every row from the right table**, with matching left rows where they exist and `NULL`s where they don't. It's the mirror image of a LEFT JOIN: `A RIGHT JOIN B` gives the same rows as `B LEFT JOIN A`.

## Key Points

- All right-table rows survive; unmatched left rows are dropped.
- Left-table columns are `NULL` for right rows with no match.
- `A RIGHT JOIN B ON ...` ≡ `B LEFT JOIN A ON ...` (only column order differs).
- Most teams write LEFT JOINs only, swapping table order, because it reads more naturally.
- Useful to answer "show every X, even those with no Y" when X is written second.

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

```sql
SELECT e.name, d.dept_name
FROM employees e
RIGHT JOIN departments d ON e.dept_id = d.dept_id;
```

| name | dept_name |
|---|---|
| Asha | Engineering |
| Ravi | Sales |
| NULL | HR |

Every department appears. HR has no employees, so `name` is NULL. Meera and John (no valid department) are dropped.

## Interview Questions

> [!question]- What does a RIGHT JOIN return?
> All rows from the right table, plus matching rows from the left table; left columns are NULL where there's no match.

> [!question]- How can you rewrite a RIGHT JOIN as a LEFT JOIN?
> Swap the table order: `A RIGHT JOIN B ON cond` is equivalent to `B LEFT JOIN A ON cond`.

> [!question]- Why do many style guides avoid RIGHT JOIN?
> Mixing LEFT and RIGHT joins makes queries harder to read. Writing everything as LEFT JOIN keeps the 'main' table first and the logic consistent.

---
[[dbms-074-joins-deep-dive|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-076-on-vs-where|Next →]]

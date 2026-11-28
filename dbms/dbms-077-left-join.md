---
course: DBMS
kind: lesson
module: 9
module_name: "SQL Joins"
order: 77
title: "LEFT JOIN"
difficulty: Core
tags: [dbms, dbms-module-9]
status: todo
---
# LEFT JOIN

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Concept
> A **LEFT JOIN** (`LEFT OUTER JOIN`) returns **every row from the left table**, with matching right-table data where it exists and `NULL`s where it doesn't. It's the go-to join for "show all X, with their Y if any" and, combined with `IS NULL`, for "find X with **no** Y".

## Key Points

- Left rows are never lost; row count ≥ left table's row count (more if a left row matches several right rows).
- Right-table columns are `NULL` for unmatched left rows.
- **Anti-join:** `LEFT JOIN ... WHERE right.key IS NULL` finds left rows without a match.
- When counting matches, use `COUNT(right.col)` (ignores NULLs), not `COUNT(*)`.
- Use `COALESCE(right.col, default)` to replace NULLs in the output.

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
LEFT JOIN departments d ON e.dept_id = d.dept_id;
```

| name | dept_name |
|---|---|
| Asha | Engineering |
| Ravi | Sales |
| Meera | NULL |
| John | NULL |

**Anti-join:** employees whose department is missing or invalid.
```sql
SELECT e.name
FROM employees e
LEFT JOIN departments d ON e.dept_id = d.dept_id
WHERE d.dept_id IS NULL;
```

| name |
|---|
| Meera |
| John |

## Interview Questions

> [!question]- What does a LEFT JOIN return?
> All rows from the left table, with matching right-table columns, or NULLs where no match exists.

> [!question]- How do you find rows in A that have no matching row in B?
> `SELECT ... FROM A LEFT JOIN B ON A.key = B.key WHERE B.key IS NULL` (or `NOT EXISTS`).

> [!question]- Can a LEFT JOIN return more rows than the left table has?
> Yes. If a left row matches several right rows, it appears once per match.

---
[[dbms-076-on-vs-where|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-078-inner-join|Next →]]

---
course: DBMS
kind: lesson
module: 9
module_name: "SQL Joins"
order: 79
title: "FULL OUTER JOIN"
difficulty: Core
tags: [dbms, dbms-module-9]
status: todo
---
# FULL OUTER JOIN

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Concept
> A **FULL OUTER JOIN** returns **all rows from both tables**: matched rows are combined, and unmatched rows from either side are kept with `NULL`s on the other side. **MySQL does not support `FULL OUTER JOIN`**, so you emulate it by combining a LEFT JOIN and a RIGHT JOIN (or a reversed LEFT JOIN) with `UNION ALL`.

## Key Points

- Result = INNER matches + unmatched left rows + unmatched right rows.
- Supported in PostgreSQL, SQL Server, Oracle and SQLite (3.39+), **not MySQL**.
- MySQL workaround: `LEFT JOIN` ∪ (`RIGHT JOIN` rows where the left side is NULL).
- Using `UNION ALL` + `IS NULL` filter avoids duplicating matched rows and avoids collapsing genuine duplicates the way plain `UNION` could.
- Typical uses: reconciling two lists (which records are only in system A, only in B, or in both).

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
-- PostgreSQL / SQL Server / SQLite
SELECT e.name, d.dept_name
FROM employees e
FULL OUTER JOIN departments d ON e.dept_id = d.dept_id;

-- MySQL equivalent
SELECT e.name, d.dept_name
FROM employees e
LEFT JOIN departments d ON e.dept_id = d.dept_id
UNION ALL
SELECT e.name, d.dept_name
FROM employees e
RIGHT JOIN departments d ON e.dept_id = d.dept_id
WHERE e.emp_id IS NULL;   -- only the right rows the LEFT JOIN missed
```

| name | dept_name |
|---|---|
| Asha | Engineering |
| Ravi | Sales |
| Meera | NULL |
| John | NULL |
| NULL | HR |

## Interview Questions

> [!question]- What does a FULL OUTER JOIN return?
> All rows from both tables: matched pairs combined, and unmatched rows from each side with NULLs for the other side's columns.

> [!question]- How do you emulate FULL OUTER JOIN in MySQL?
> Take the LEFT JOIN, then UNION ALL the RIGHT JOIN rows whose left key IS NULL (the right rows that had no match).

> [!question]- Why not just `LEFT JOIN UNION RIGHT JOIN`?
> It works for most data, but UNION also collapses genuinely duplicate result rows. The UNION ALL + IS NULL version keeps exact row counts and avoids the de-duplication cost.

---
[[dbms-078-inner-join|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-080-cross-join|Next →]]

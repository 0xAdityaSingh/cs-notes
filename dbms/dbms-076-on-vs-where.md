---
course: DBMS
kind: lesson
module: 9
module_name: "SQL Joins"
order: 76
title: "ON vs. WHERE"
difficulty: Core
tags: [dbms, dbms-module-9]
status: todo
---
# ON vs. WHERE

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Concept
> For **INNER** joins, a condition in `ON` and the same condition in `WHERE` give the same result. For **OUTER** joins they don't. `ON` decides **which rows match** (unmatched rows are still kept, with NULLs); `WHERE` **filters the final result**, and can throw away the very rows the outer join was meant to keep.

## Key Points

- `ON`: evaluated while matching; part of the join itself.
- `WHERE`: evaluated after the join; filters result rows.
- INNER JOIN: `ON` vs `WHERE` placement doesn't change the result.
- LEFT JOIN + filter on the **right** table in `WHERE` → NULL rows fail the test → behaves like an INNER JOIN.
- Put conditions about the right table in `ON` to keep all left rows; put conditions about the left table in `WHERE`.
- Exception: `WHERE right.col IS NULL` is intentional: it finds left rows with no match (anti-join).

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

**Condition in `ON`:** match only Sales, but keep every employee.
```sql
SELECT e.name, d.dept_name
FROM employees e
LEFT JOIN departments d
  ON e.dept_id = d.dept_id AND d.dept_name = 'Sales';
```

| name | dept_name |
|---|---|
| Asha | NULL |
| Ravi | Sales |
| Meera | NULL |
| John | NULL |

**Condition in `WHERE`:** join first, then keep only Sales rows.
```sql
SELECT e.name, d.dept_name
FROM employees e
LEFT JOIN departments d ON e.dept_id = d.dept_id
WHERE d.dept_name = 'Sales';
```

| name | dept_name |
|---|---|
| Ravi | Sales |

## Interview Questions

> [!question]- Does it matter whether a condition goes in ON or WHERE?
> Not for INNER JOINs. For OUTER JOINs it does: ON controls matching (unmatched rows are kept with NULLs), while WHERE filters the joined result and can remove those NULL-extended rows.

> [!question]- Why does `LEFT JOIN d ... WHERE d.col = 'x'` behave like an INNER JOIN?
> Unmatched left rows have NULL in d.col, and `NULL = 'x'` is not true, so WHERE removes them, leaving only matched rows.

> [!question]- When is a right-table condition in WHERE correct after a LEFT JOIN?
> When it's `IS NULL` on the join key, to find left rows with no match (an anti-join).

---
[[dbms-075-right-join|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-077-left-join|Next →]]

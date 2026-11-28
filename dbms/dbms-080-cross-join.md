---
course: DBMS
kind: lesson
module: 9
module_name: "SQL Joins"
order: 80
title: "CROSS JOIN"
difficulty: Core
tags: [dbms, dbms-module-9]
status: todo
---
# CROSS JOIN

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Concept
> A **CROSS JOIN** returns the **Cartesian product**: every row of the first table paired with every row of the second. It has no join condition. With m and n rows, the result has **m × n** rows, so it's useful for generating combinations and dangerous on big tables.

## Key Points

- No `ON` clause; result size = rows(A) × rows(B).
- Uses: all user–category pairs, size × colour variants, calendar × product grids (to fill gaps with zeros).
- An INNER JOIN with a forgotten or always-true condition behaves like a cross join (an accidental row explosion).
- `FROM a, b` without a `WHERE` condition is also a cross join.
- In MySQL, `CROSS JOIN` with an `ON` clause acts like an INNER JOIN; keep it for true cross products.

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
CROSS JOIN departments d
WHERE e.emp_id <= 2;          -- just Asha and Ravi, to keep it short
```

| name | dept_name |
|---|---|
| Asha | Engineering |
| Asha | Sales |
| Asha | HR |
| Ravi | Engineering |
| Ravi | Sales |
| Ravi | HR |

Without the filter: 4 employees × 3 departments = **12** rows.

## Interview Questions

> [!question]- What does a CROSS JOIN produce?
> The Cartesian product: every row of one table combined with every row of the other, m × n rows in total.

> [!question]- Give a practical use of a CROSS JOIN.
> Generating all combinations, e.g. every (date, product) pair so a later LEFT JOIN to sales can show zero-sale days.

> [!question]- How can a query accidentally become a cross join?
> By listing tables with commas and forgetting the WHERE join condition, or by writing a join condition that's always true.

---
[[dbms-079-full-outer-join|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-081-implicit-join|Next →]]

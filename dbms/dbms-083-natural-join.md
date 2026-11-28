---
course: DBMS
kind: lesson
module: 9
module_name: "SQL Joins"
order: 83
title: "NATURAL JOIN"
difficulty: Core
tags: [dbms, dbms-module-9]
status: todo
---
# NATURAL JOIN

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Concept
> A **NATURAL JOIN** joins two tables automatically on **all columns that have the same name**, without an `ON` clause. It's short, but fragile: adding or renaming a column can silently change the join condition, so it's best avoided in production code.

## Key Points

- Join condition = equality on every identically named column.
- The shared columns appear **once** in the result.
- `NATURAL LEFT JOIN` / `NATURAL RIGHT JOIN` also exist.
- If no columns share a name, it becomes a **cross join**.
- Hidden risk: common names like `id`, `name`, `created_at` get joined on unintentionally.
- `JOIN ... USING (col)` is a safer middle ground: shared name, but you list the columns explicitly.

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

`employees` and `departments` share only `dept_id`, so these are equivalent:

```sql
SELECT name, dept_name FROM employees NATURAL JOIN departments;
SELECT name, dept_name FROM employees JOIN departments USING (dept_id);
```

| name | dept_name |
|---|---|
| Asha | Engineering |
| Ravi | Sales |

If someone later adds a `name` column to `departments`, the NATURAL JOIN would also require `employees.name = departments.name` and return no rows, with no error.

## Interview Questions

> [!question]- What is a NATURAL JOIN?
> A join that automatically uses equality on all columns with the same name in both tables, and lists those columns once in the result.

> [!question]- Why is NATURAL JOIN risky?
> The join condition is implicit: adding or renaming a column with a common name changes the join silently, which can return wrong or empty results.

> [!question]- What happens if two tables share no column names in a NATURAL JOIN?
> There's no join condition, so it becomes a cross join (Cartesian product).

---
[[dbms-082-self-join|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-084-employees-and-their-departments|Next →]]

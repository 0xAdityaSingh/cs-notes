---
course: DBMS
kind: lesson
module: 10
module_name: "Subqueries"
order: 110
title: "Introduction to Subqueries (IN)"
difficulty: Basic
tags: [dbms, dbms-module-10]
status: todo
---
# Introduction to Subqueries (IN)

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Concept
> `IN (subquery)` keeps outer rows whose value appears in the list the subquery returns. It reads naturally ("employees in departments named Sales or Engineering") and avoids duplicate rows a join might create. The trap is **`NOT IN` with NULLs**: if the subquery list contains a single `NULL`, `NOT IN` returns no rows at all.

## Key Points

- `x IN (SELECT col ...)` is true if x equals any value in the list.
- The subquery must return exactly **one column** (or a matching row tuple, e.g. `(a, b) IN (SELECT a, b ...)`).
- `IN` never produces duplicates of the outer row, unlike an inner join to a one-to-many table.
- `x NOT IN (list)` is `x <> v1 AND x <> v2 ...`; any `NULL` in the list makes the whole condition UNKNOWN → row dropped.
- Fix `NOT IN` with `WHERE col IS NOT NULL` in the subquery, or use `NOT EXISTS`.
- For very large lists, `EXISTS` or a join is usually as fast or faster (MySQL turns `IN` into a semi-join).

## Example

Employees who work in **Engineering** or **Sales**:

```sql
SELECT name
FROM employees
WHERE dept_id IN (SELECT id FROM departments WHERE name IN ('Engineering', 'Sales'));
```

| name |
|---|
| Asha |
| Ravi |
| Meera |
| Kabir |

**The NOT IN trap.** Departments with no employees: Legal should come back, but Dev's `dept_id` is `NULL`:

```sql
SELECT name FROM departments
WHERE id NOT IN (SELECT dept_id FROM employees);   -- returns NOTHING
```

Result: **0 rows**. With the NULL filtered out:

```sql
SELECT name FROM departments
WHERE id NOT IN (SELECT dept_id FROM employees WHERE dept_id IS NOT NULL);
```

| name |
|---|
| Legal |

## Interview Questions

> [!question]- Why can NOT IN return no rows?
> `x NOT IN (a, b, NULL)` expands to `x <> a AND x <> b AND x <> NULL`. The last comparison is UNKNOWN, so the whole condition can never be TRUE and every row is filtered out.

> [!question]- How do you safely write an anti-join?
> Use `NOT EXISTS (SELECT 1 FROM t WHERE t.col = outer.col)`, which isn't affected by NULLs, or filter NULLs inside the NOT IN subquery, or use `LEFT JOIN ... WHERE t.col IS NULL`.

> [!question]- Can IN compare multiple columns?
> Yes, with row constructors: `WHERE (player_id, event_date) IN (SELECT player_id, MIN(event_date) FROM activity GROUP BY player_id)`. MySQL 8 and SQLite both support it.

---
[[dbms-109-everything-about-subqueries|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-111-exists-and-not-exists|Next →]]

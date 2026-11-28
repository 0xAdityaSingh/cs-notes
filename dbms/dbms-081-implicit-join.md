---
course: DBMS
kind: lesson
module: 9
module_name: "SQL Joins"
order: 81
title: "IMPLICIT JOIN"
difficulty: Core
tags: [dbms, dbms-module-9]
status: todo
---
# IMPLICIT JOIN

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Concept
> An **implicit join** is the old (SQL-89) style: list the tables separated by **commas** in `FROM` and put the join condition in `WHERE`. It's equivalent to an INNER JOIN, but mixes join logic with filters and makes it easy to forget a condition, so the explicit `JOIN ... ON` syntax is preferred.

## Key Points

- `FROM a, b WHERE a.id = b.a_id` ≡ `FROM a JOIN b ON a.id = b.a_id`.
- Forgetting the `WHERE` condition silently produces a **cross join**.
- Can only express inner joins; outer joins need explicit `LEFT/RIGHT JOIN`.
- In MySQL, the comma has **lower precedence** than `JOIN`, so mixing `a, b JOIN c ON a.x = c.x` can fail with "unknown column".
- Performance is the same; the optimizer treats both forms alike.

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
-- Implicit (comma) join
SELECT e.name, d.dept_name
FROM employees e, departments d
WHERE e.dept_id = d.dept_id;

-- Explicit join (preferred)
SELECT e.name, d.dept_name
FROM employees e
JOIN departments d ON e.dept_id = d.dept_id;
```

Both return:

| name | dept_name |
|---|---|
| Asha | Engineering |
| Ravi | Sales |

## Interview Questions

> [!question]- What is an implicit join?
> Joining by listing tables with commas in FROM and writing the join condition in WHERE. It's equivalent to an INNER JOIN.

> [!question]- Why is explicit JOIN syntax preferred?
> It separates join conditions (ON) from filters (WHERE), supports outer joins, and makes a missing join condition obvious instead of silently producing a cross join.

> [!question]- Is an implicit join slower than an explicit one?
> No, the optimizer produces the same plan; the difference is readability and safety.

---
[[dbms-080-cross-join|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-082-self-join|Next →]]

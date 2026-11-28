---
course: DBMS
kind: lesson
module: 8
module_name: "Set Operations"
order: 69
title: "Intersection"
difficulty: Core
tags: [dbms, dbms-module-8]
status: todo
---
# Intersection

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 8: Set Operations</span>

> [!abstract] Concept
> `INTERSECT` returns only the rows that appear in **both** query results (distinct). Its sibling `EXCEPT` returns rows from the first result that **don't** appear in the second. MySQL added both only in **8.0.31**; on older versions you write them with `IN`, `EXISTS` or a join.

## Key Points

- `INTERSECT` = rows present in both; `EXCEPT` = rows in the first, minus those in the second.
- Both return **distinct** rows by default and compare whole rows (NULLs equal).
- MySQL 8.0.31+: `INTERSECT`, `EXCEPT` (and `INTERSECT ALL`, `EXCEPT ALL`).
- Workaround for INTERSECT: `SELECT DISTINCT ... WHERE col IN (SELECT col FROM other)` or an inner join + `DISTINCT`.
- Workaround for EXCEPT: `NOT EXISTS` or `LEFT JOIN ... WHERE other.col IS NULL` (avoid `NOT IN` when the subquery can return NULL).

## Example

`customers_2023`

| name |
|---|
| Asha |
| Ravi |
| Meera |

`customers_2024`

| name |
|---|
| Ravi |
| John |
| Meera |

```sql
-- MySQL 8.0.31+
SELECT name FROM customers_2023
INTERSECT
SELECT name FROM customers_2024;

-- Any MySQL version
SELECT DISTINCT a.name
FROM customers_2023 a
WHERE a.name IN (SELECT name FROM customers_2024);
```

| name |
|---|
| Meera |
| Ravi |

`SELECT name FROM customers_2023 EXCEPT SELECT name FROM customers_2024` returns only **Asha** (a 2023 customer who didn't come back).

## Interview Questions

> [!question]- How do you write INTERSECT in MySQL versions before 8.0.31?
> SELECT DISTINCT the columns from the first table WHERE the key is IN (or EXISTS in) the second table, or inner join the two and use DISTINCT.

> [!question]- What does EXCEPT return?
> Distinct rows from the first query that don't appear in the second query's result.

> [!question]- Why can NOT IN be dangerous as an EXCEPT replacement?
> If the subquery returns any NULL, `x NOT IN (...)` is never true, so the query returns no rows. NOT EXISTS or a LEFT JOIN anti-join handles NULLs correctly.

---
[[dbms-068-difference-between-union-and-union-all|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-070-combine-active-and-archived-users|Next →]]

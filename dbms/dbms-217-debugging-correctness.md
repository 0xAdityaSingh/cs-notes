---
course: DBMS
kind: lesson
module: 19
module_name: "Query Performance"
order: 217
title: "Debugging Correctness"
difficulty: Core
tags: [dbms, dbms-module-19]
status: todo
---
# Debugging Correctness

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 19: Query Performance</span>

> [!abstract] Concept
> A query can run fast and still be **wrong**. Correctness bugs are dangerous because nothing errors out. The usual culprits are **join fan-out** (one-to-many joins duplicating rows before aggregating), **NULL semantics**, **LEFT JOINs silently turned into INNER JOINs**, wrong **GROUP BY** granularity, and **NOT IN with NULLs**.

## Key Points

- **Fan-out:** joining orders to order_items before `SUM(orders.amount)` counts each order once per item. Aggregate first, then join.
- **NULL comparisons:** `col = NULL` is never true; use `IS NULL`. `NULL <> 'x'` is also unknown, so those rows drop out of `WHERE col <> 'x'`.
- **NOT IN with a NULL** in the subquery returns no rows; prefer `NOT EXISTS`.
- **LEFT JOIN + WHERE on the right table** (`WHERE r.status = 'x'`) removes unmatched rows; put the condition in `ON` instead.
- **COUNT(*) vs COUNT(col):** the second skips NULLs.
- Debug by checking row counts at each step: run the query piece by piece and compare counts with what you expect.

## Example

```sql
-- Wrong: each order's amount is repeated once per item, so totals are inflated
SELECT o.customer_id, SUM(o.amount) AS total
FROM orders o
JOIN order_items i ON i.order_id = o.id
GROUP BY o.customer_id;

-- Right: aggregate at the order level, join only what you need
SELECT o.customer_id, SUM(o.amount) AS total
FROM orders o
WHERE EXISTS (SELECT 1 FROM order_items i WHERE i.order_id = o.id)
GROUP BY o.customer_id;

-- Wrong: returns nothing if any manager_id is NULL
SELECT name FROM employees
WHERE id NOT IN (SELECT manager_id FROM employees);

-- Right
SELECT e.name FROM employees e
WHERE NOT EXISTS (SELECT 1 FROM employees m WHERE m.manager_id = e.id);
```

## Interview Questions

> [!question]- Why can joining before aggregating give inflated sums?
> In a one-to-many join, each row of the 'one' side is repeated once per matching row on the 'many' side, so SUM or COUNT over 'one'-side columns counts it multiple times.

> [!question]- Why does NOT IN return no rows when the subquery contains NULL?
> x NOT IN (a, NULL) means x <> a AND x <> NULL. The second comparison is UNKNOWN, so the whole condition is never TRUE. NOT EXISTS doesn't have this problem.

> [!question]- How can a WHERE clause turn a LEFT JOIN into an INNER JOIN?
> Unmatched rows have NULLs in the right table's columns. A WHERE condition on those columns (other than IS NULL) is not TRUE for them, so they get filtered out. Put such conditions in the ON clause.

---
[[dbms-216-query-performance|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-218-views-and-materialized-views|Next →]]

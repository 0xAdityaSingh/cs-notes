---
course: DBMS
kind: lesson
module: 10
module_name: "Subqueries"
order: 111
title: "EXISTS and NOT EXISTS"
difficulty: Core
tags: [dbms, dbms-module-10]
status: todo
---
# EXISTS and NOT EXISTS

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Concept
> `EXISTS (subquery)` is true if the subquery returns **at least one row**, and `NOT EXISTS` is true if it returns **none**. The subquery's select list doesn't matter (`SELECT 1` is the convention); only whether a row exists. They're almost always **correlated** with the outer query and are the safest way to write semi-joins and anti-joins.

## Key Points

- `EXISTS` stops at the first matching row: no need to count or fetch everything.
- `NOT EXISTS` is **NULL-safe**, unlike `NOT IN`.
- Typical uses: "customers with at least one order", "products never ordered", "departments without employees".
- `SELECT *`, `SELECT 1` or `SELECT NULL` inside EXISTS behave the same.
- MySQL 8 optimizes EXISTS / NOT EXISTS into semi-joins / anti-joins.
- EXISTS returns only TRUE or FALSE, never UNKNOWN.

## Example

Departments that **have** employees:

```sql
SELECT d.name
FROM departments d
WHERE EXISTS (SELECT 1 FROM employees e WHERE e.dept_id = d.id);
```

| name |
|---|
| Engineering |
| Sales |
| HR |

Departments with **no** employees. Works even though Dev's `dept_id` is NULL:

```sql
SELECT d.name
FROM departments d
WHERE NOT EXISTS (SELECT 1 FROM employees e WHERE e.dept_id = d.id);
```

| name |
|---|
| Legal |

```mermaid
flowchart TD
    A[For each department row] --> B{"Any employee with e.dept_id = d.id?"}
    B -->|"yes, stop at first match"| C[EXISTS is TRUE]
    B -->|no rows| D[NOT EXISTS is TRUE]
```

## Interview Questions

> [!question]- EXISTS vs IN?
> IN compares a value against a list; EXISTS checks whether a correlated subquery returns any row. EXISTS short-circuits on the first match and NOT EXISTS is safe with NULLs, while NOT IN breaks if the list contains NULL.

> [!question]- Does it matter what you SELECT inside EXISTS?
> No. Only the existence of a row matters, so `SELECT 1`, `SELECT *` and `SELECT NULL` are equivalent.

> [!question]- Write a query for customers who have never placed an order.
> `SELECT c.* FROM customers c WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id);`

---
[[dbms-110-introduction-to-subqueries-in|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-112-correlated-subqueries|Next →]]

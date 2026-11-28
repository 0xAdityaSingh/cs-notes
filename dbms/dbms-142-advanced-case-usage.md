---
course: DBMS
kind: lesson
module: 11
module_name: "Functions (Math and Conditional)"
order: 142
title: "Advanced CASE Usage"
difficulty: Core
tags: [dbms, dbms-module-11]
status: todo
---
# Advanced CASE Usage

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Concept
> Beyond simple labels, CASE can be **nested**, used inside **WHERE**, **GROUP BY** and **JOIN** conditions, and combined with aggregates and window functions. A few rules matter at this level: CASE **short-circuits** (later branches aren't evaluated once one matches), it **can't be indexed** when used on a column in WHERE, and its **result type** is decided from all branches.

## Key Points

- **Nested CASE:** a THEN can contain another CASE; flatten with combined conditions when it gets deep.
- **CASE in WHERE:** works, but `WHERE CASE ... END = 1` hides the column from the index. Rewrite as plain `AND`/`OR` conditions when possible.
- **CASE in GROUP BY:** group by the same CASE expression (or its alias in MySQL) to aggregate per bucket.
- **Short-circuit:** `CASE WHEN qty = 0 THEN 0 ELSE total / qty END` avoids dividing by zero.
- **Type:** mixing `'N/A'` and numbers makes the column a string; sorting it then sorts text, not numbers.
- **CASE vs COALESCE:** `COALESCE(a, b)` is shorthand for `CASE WHEN a IS NOT NULL THEN a ELSE b END`.

## Example

```sql
SELECT CASE WHEN total >= 1000 THEN 'gold'
            WHEN total >= 500  THEN 'silver'
            ELSE 'bronze' END                       AS tier,
       COUNT(*)                                     AS customers,
       ROUND(AVG(CASE WHEN orders = 0 THEN 0
                      ELSE total / orders END), 2)  AS avg_order_value
FROM customer_stats
GROUP BY tier
ORDER BY FIELD(tier, 'gold', 'silver', 'bronze');
```

| tier | customers | avg_order_value |
|---|---|---|
| gold | 12 | 410.50 |
| silver | 30 | 180.25 |
| bronze | 85 | 62.10 |

`FIELD(value, list...)` is MySQL's shortcut for "position in this list"; a CASE in ORDER BY does the same thing portably.

## Interview Questions

> [!question]- Why can CASE inside WHERE hurt performance?
> Wrapping a column in an expression makes the condition non-sargable: the optimizer can't use an index on that column, so it may scan the whole table. Rewriting into plain AND/OR comparisons lets indexes be used.

> [!question]- How does CASE help avoid division by zero?
> CASE evaluates branches in order and stops at the first match, so `CASE WHEN qty = 0 THEN 0 ELSE total / qty END` never performs the division when qty is 0.

> [!question]- What's the result type of `CASE WHEN x > 0 THEN x ELSE 'none' END`?
> A string type, because the branches mix a number and a string. Numbers then sort and compare as text, which is usually a bug; return NULL instead of 'none' to keep it numeric.

---
[[dbms-141-case-practical-examples|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-143-valid-triangle-check|Next →]]

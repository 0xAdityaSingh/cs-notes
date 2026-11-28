---
course: DBMS
kind: lesson
module: 8
module_name: "Set Operations"
order: 67
title: "UNION ALL"
difficulty: Basic
tags: [dbms, dbms-module-8]
status: todo
---
# UNION ALL

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 8: Set Operations</span>

> [!abstract] Concept
> `UNION ALL` stacks the rows of two queries and **keeps every row**, including duplicates. It does no de-duplication work, so it's faster and is the right choice whenever duplicates are impossible or meaningful (e.g. summing quantities).

## Key Points

- Result row count = rows from query 1 + rows from query 2, always.
- No sort or hash step → cheaper than `UNION`, and can stream rows.
- Use when sources are disjoint (e.g. `orders_2023` and `orders_2024`) or when duplicates matter (counts, sums).
- Common pattern: `UNION ALL` inside a subquery/CTE, then aggregate (`GROUP BY`) outside.
- Also used to **unpivot** columns into rows (one `SELECT` per column).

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
SELECT name FROM customers_2023
UNION ALL
SELECT name FROM customers_2024
ORDER BY name;
```

| name |
|---|
| Asha |
| John |
| Meera |
| Meera |
| Ravi |
| Ravi |

All 3 + 3 = 6 rows are kept.

## Interview Questions

> [!question]- When should you prefer UNION ALL over UNION?
> Whenever duplicates can't occur (disjoint sources) or must be kept (e.g. you'll SUM or COUNT afterwards). It's also faster because it skips de-duplication.

> [!question]- How many rows does UNION ALL return for inputs of 5 and 7 rows?
> Always 12.

> [!question]- How do you total a quantity stored in two tables?
> UNION ALL the rows in a subquery or CTE, then GROUP BY and SUM in the outer query. UNION would wrongly drop identical rows before summing.

---
[[dbms-066-union|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-068-difference-between-union-and-union-all|Next →]]

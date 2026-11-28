---
course: DBMS
kind: lesson
module: 14
module_name: "Window Functions"
order: 176
title: "Everything about Window Functions"
difficulty: Core
tags: [dbms, dbms-module-14]
status: todo
---
# Everything about Window Functions

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 14: Window Functions</span>

> [!abstract] Concept
> A **window function** computes a value for each row using a **set of related rows** (the *window*) without collapsing them. `GROUP BY` turns many rows into one per group; a window function keeps every row and adds a column such as a rank, a running total, or the previous row's value. The syntax is always `function(...) OVER (...)`.

## Key Points

- Window functions **don't reduce rows**: the output has as many rows as the input.
- `OVER ()` with nothing inside → the window is the whole result set.
- `PARTITION BY` splits rows into independent groups; `ORDER BY` inside `OVER` orders rows within each partition.
- Families: **aggregate** (`SUM`, `AVG`, `COUNT` … `OVER`), **ranking** (`ROW_NUMBER`, `RANK`, `DENSE_RANK`, `NTILE`), **offset** (`LAG`, `LEAD`), **value** (`FIRST_VALUE`, `LAST_VALUE`, `NTH_VALUE`), **distribution** (`PERCENT_RANK`, `CUME_DIST`).
- Evaluated **after** `WHERE`, `GROUP BY` and `HAVING`, **before** the final `ORDER BY` and `LIMIT`, so you can't filter on them in `WHERE`; wrap them in a subquery or CTE.
- Available in MySQL 8.0+, PostgreSQL, SQL Server, Oracle and SQLite 3.25+.

## Example

Sample table `emp`:

| name | dept | salary |
|---|---|---|
| Asha | Eng | 120 |
| Ben | Eng | 100 |
| Cara | Eng | 100 |
| Dev | Eng | 90 |
| Esha | Sales | 80 |
| Farid | Sales | 80 |
| Gita | Sales | 70 |

`GROUP BY` collapses each department to one row:

```sql
SELECT dept, AVG(salary) AS avg_sal FROM emp GROUP BY dept
```

| dept | avg_sal |
|---|---|
| Eng | 102.50 |
| Sales | 76.67 |

A window function keeps every employee and adds the department average beside them:

```sql
SELECT name, dept, salary,
       AVG(salary) OVER (PARTITION BY dept) AS dept_avg
FROM emp
```

| name | dept | salary | dept_avg |
|---|---|---|---|
| Asha | Eng | 120 | 102.50 |
| Ben | Eng | 100 | 102.50 |
| Cara | Eng | 100 | 102.50 |
| Dev | Eng | 90 | 102.50 |
| Esha | Sales | 80 | 76.67 |
| Farid | Sales | 80 | 76.67 |
| Gita | Sales | 70 | 76.67 |

```mermaid
flowchart LR
    A[FROM / JOIN] --> B[WHERE] --> C[GROUP BY] --> D[HAVING] --> E["Window functions"] --> F[SELECT list] --> G[ORDER BY] --> H[LIMIT]
```

## Interview Questions

> [!question]- Window function vs GROUP BY?
> GROUP BY collapses each group into one output row. A window function computes a value over a group of rows but returns every input row, so you can show detail and aggregate side by side.

> [!question]- Why can't you use a window function in WHERE?
> WHERE runs before window functions are computed. Compute the window value in a subquery or CTE, then filter on it in the outer query.

> [!question]- What does OVER () with empty parentheses mean?
> The window is the entire result set, e.g. `SUM(x) OVER ()` puts the grand total on every row.

---
[[dbms-175-inactive-sellers|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-177-core-mental-model-over-partition-by-order-by|Next →]]

---
course: DBMS
kind: lesson
module: 14
module_name: "Window Functions"
order: 183
title: "Named Windows"
difficulty: Core
tags: [dbms, dbms-module-14]
status: todo
---
# Named Windows

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 14: Window Functions</span>

> [!abstract] Concept
> A **named window** defines a window specification once in a `WINDOW` clause and reuses it by name in several `OVER` clauses. It removes copy-pasted `PARTITION BY … ORDER BY …` text and keeps several window columns consistent. A named window can also be extended, e.g. `OVER (w ROWS BETWEEN 1 PRECEDING AND CURRENT ROW)`.

## Key Points

- Syntax: `... OVER w ... FROM t WINDOW w AS (PARTITION BY a ORDER BY b)`.
- The `WINDOW` clause sits after `HAVING` and before `ORDER BY`.
- Several names can be defined: `WINDOW w1 AS (...), w2 AS (w1 ORDER BY c)`.
- Extending `OVER (w ...)` can add ORDER BY or a frame, but can't override a PARTITION BY already in w.
- Supported in MySQL 8, PostgreSQL and SQLite; not in SQL Server.

## Example

```sql
SELECT name, dept, salary,
       RANK()      OVER w                                         AS rnk,
       SUM(salary) OVER w                                         AS running,
       AVG(salary) OVER (w ROWS BETWEEN 1 PRECEDING AND CURRENT ROW) AS avg_with_prev
FROM emp
WINDOW w AS (PARTITION BY dept ORDER BY salary DESC, name)
ORDER BY dept, salary DESC, name
```

| name | dept | salary | rnk | running | avg_with_prev |
|---|---|---|---|---|---|
| Asha | Eng | 120 | 1 | 120 | 120.00 |
| Ben | Eng | 100 | 2 | 220 | 110.00 |
| Cara | Eng | 100 | 3 | 320 | 100.00 |
| Dev | Eng | 90 | 4 | 410 | 95.00 |
| Esha | Sales | 80 | 1 | 80 | 80.00 |
| Farid | Sales | 80 | 2 | 160 | 80.00 |
| Gita | Sales | 70 | 3 | 230 | 75.00 |

## Interview Questions

> [!question]- What is a named window?
> A window specification defined once in a WINDOW clause and referenced by name in multiple OVER clauses.

> [!question]- Where does the WINDOW clause go?
> After HAVING and before ORDER BY in the SELECT statement.

> [!question]- Can you add a frame to a named window?
> Yes: OVER (w ROWS BETWEEN 1 PRECEDING AND CURRENT ROW) reuses w's partitioning and ordering and adds the frame.

---
[[dbms-182-distribution-helpers|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-184-real-life-use-cases|Next →]]

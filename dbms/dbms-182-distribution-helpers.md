---
course: DBMS
kind: lesson
module: 14
module_name: "Window Functions"
order: 182
title: "Distribution Helpers"
difficulty: Core
tags: [dbms, dbms-module-14]
status: todo
---
# Distribution Helpers

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 14: Window Functions</span>

> [!abstract] Concept
> **Distribution functions** tell you where a row sits relative to the rest of its partition: `PERCENT_RANK()` = (rank − 1) / (rows − 1), from 0 to 1; `CUME_DIST()` = fraction of rows with a value ≤ the current row's, from 1/n to 1. With `NTILE`, they answer percentile-style questions.

## Key Points

- `PERCENT_RANK` = (RANK − 1) / (N − 1); first row is always 0, ties share a value.
- `CUME_DIST` = (rows with value ≤ current, peers included) / N; last value is always 1.
- "Top 10%": `PERCENT_RANK() OVER (ORDER BY score DESC) <= 0.1`, or `NTILE(10) … = 1`.
- A single-row partition gives `PERCENT_RANK` = 0 and `CUME_DIST` = 1.
- MySQL returns these as DOUBLE.

## Example

```sql
SELECT name, salary,
       RANK()         OVER (ORDER BY salary) AS rnk,
       PERCENT_RANK() OVER (ORDER BY salary) AS pct_rank,
       CUME_DIST()    OVER (ORDER BY salary) AS cume_dist
FROM emp
ORDER BY salary, name
```

| name | salary | rnk | pct_rank | cume_dist |
|---|---|---|---|---|
| Gita | 70 | 1 | 0.00 | 0.14 |
| Esha | 80 | 2 | 0.17 | 0.43 |
| Farid | 80 | 2 | 0.17 | 0.43 |
| Dev | 90 | 4 | 0.50 | 0.57 |
| Ben | 100 | 5 | 0.67 | 0.86 |
| Cara | 100 | 5 | 0.67 | 0.86 |
| Asha | 120 | 7 | 1.00 | 1.00 |

Seven rows: Esha and Farid tie at 80 with rank 2 → `PERCENT_RANK` = (2 − 1) / 6 = 0.17; 3 of 7 salaries are ≤ 80 → `CUME_DIST` = 0.43.

## Interview Questions

> [!question]- PERCENT_RANK vs CUME_DIST?
> PERCENT_RANK is (rank − 1)/(n − 1): the relative rank, starting at 0. CUME_DIST is the fraction of rows with a value less than or equal to the current one, ending at 1.

> [!question]- How do you select the top 25% of rows by score?
> Use NTILE(4) OVER (ORDER BY score DESC) = 1, or PERCENT_RANK() OVER (ORDER BY score DESC) < 0.25, inside a CTE.

> [!question]- What does PERCENT_RANK return for a partition with one row?
> 0, since the formula defines (n − 1) = 0 as giving 0.

---
[[dbms-181-value-window-functions|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-183-named-windows|Next →]]

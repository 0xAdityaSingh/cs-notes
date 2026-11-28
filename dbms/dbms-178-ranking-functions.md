---
course: DBMS
kind: lesson
module: 14
module_name: "Window Functions"
order: 178
title: "Ranking Functions"
difficulty: Core
tags: [dbms, dbms-module-14]
status: todo
---
# Ranking Functions

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 14: Window Functions</span>

> [!abstract] Concept
> **Ranking functions** number rows within a partition according to the `ORDER BY` inside `OVER`. They differ only in how they treat **ties**: `ROW_NUMBER` never ties, `RANK` ties and then **skips** numbers, `DENSE_RANK` ties **without gaps**. `NTILE(n)` splits the rows into n roughly equal buckets.

## Key Points

- `ROW_NUMBER()`: 1, 2, 3, 4 … unique even for ties (tie order is arbitrary unless you add a tiebreaker column).
- `RANK()`: ties share a rank, then the next rank skips (1, 2, 2, 4).
- `DENSE_RANK()`: ties share a rank, no gaps (1, 2, 2, 3).
- `NTILE(n)`: bucket number 1..n; earlier buckets get the extra rows when it doesn't divide evenly.
- Top-N per group: rank in a CTE, then filter `WHERE rnk <= N` outside.
- "Top 3 salaries" (distinct values) → `DENSE_RANK`; "top 3 people" → `ROW_NUMBER`.

## Example

```sql
SELECT name, dept, salary,
       ROW_NUMBER() OVER (PARTITION BY dept ORDER BY salary DESC, name) AS row_num,
       RANK()       OVER (PARTITION BY dept ORDER BY salary DESC)       AS rnk,
       DENSE_RANK() OVER (PARTITION BY dept ORDER BY salary DESC)       AS dense_rnk,
       NTILE(2)     OVER (PARTITION BY dept ORDER BY salary DESC, name) AS half
FROM emp
ORDER BY dept, salary DESC, name
```

| name | dept | salary | row_num | rnk | dense_rnk | half |
|---|---|---|---|---|---|---|
| Asha | Eng | 120 | 1 | 1 | 1 | 1 |
| Ben | Eng | 100 | 2 | 2 | 2 | 1 |
| Cara | Eng | 100 | 3 | 2 | 2 | 2 |
| Dev | Eng | 90 | 4 | 4 | 3 | 2 |
| Esha | Sales | 80 | 1 | 1 | 1 | 1 |
| Farid | Sales | 80 | 2 | 1 | 1 | 1 |
| Gita | Sales | 70 | 3 | 3 | 2 | 2 |

`ROW_NUMBER` and `NTILE` use `name` as a tiebreaker so they're deterministic; `RANK` and `DENSE_RANK` order by salary only, so ties stay ties. In Eng, Ben and Cara tie at 100: `RANK` gives both 2 and jumps to 4 for Dev, `DENSE_RANK` gives Dev 3. `NTILE(2)` puts 2 rows in each half of Eng, and 2 + 1 in Sales.

## Interview Questions

> [!question]- RANK vs DENSE_RANK vs ROW_NUMBER?
> ROW_NUMBER gives unique sequential numbers. RANK gives ties the same number and skips the next ones (1,2,2,4). DENSE_RANK gives ties the same number without gaps (1,2,2,3).

> [!question]- How do you get the top 2 earners in each department?
> In a CTE compute ROW_NUMBER() (or DENSE_RANK() if ties should all qualify) OVER (PARTITION BY dept ORDER BY salary DESC), then select rows where the rank is <= 2.

> [!question]- Why add a tiebreaker to ROW_NUMBER's ORDER BY?
> With ties, the order among equal rows is undefined, so ROW_NUMBER can vary between runs. A unique tiebreaker column makes the result deterministic.

---
[[dbms-177-core-mental-model-over-partition-by-order-by|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-179-offset-functions|Next →]]

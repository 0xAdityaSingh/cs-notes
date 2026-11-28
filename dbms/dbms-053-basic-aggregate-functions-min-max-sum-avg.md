---
course: DBMS
kind: lesson
module: 7
module_name: "Aggregation and Analysis"
order: 53
title: "Basic Aggregate Functions (MIN, MAX, SUM, AVG)"
difficulty: Basic
tags: [dbms, dbms-module-7]
status: todo
---
# Basic Aggregate Functions (MIN, MAX, SUM, AVG)

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 7: Aggregation and Analysis</span>

> [!abstract] Concept
> The basic aggregate functions summarise a column across a group: `MIN` (smallest), `MAX` (largest), `SUM` (total) and `AVG` (mean). All of them **skip NULL values**, and on an empty set they return NULL.

## Key Points

- `MIN` / `MAX` work on numbers, strings and dates (`MIN(hired)` = earliest hire).
- `SUM` / `AVG` need numeric values.
- `AVG(col)` = `SUM(col) / COUNT(col)`: rows with NULL are excluded from both, not treated as 0.
- Want NULL treated as 0? Use `AVG(COALESCE(col, 0))`.
- `SUM` of no rows is NULL, not 0: wrap in `COALESCE(SUM(x), 0)`.
- `SUM(DISTINCT x)` / `AVG(DISTINCT x)` aggregate only unique values.

## Example

Examples on this page use this `employees` table:

| id | name | dept | salary | manager_id | email | hired |
|---|---|---|---|---|---|---|
| 1 | Asha | Eng | 90000 | NULL | asha@corp.com | 2019-03-01 |
| 2 | Ben | Eng | 75000 | 1 | ben@corp.com | 2020-07-15 |
| 3 | Chen | Sales | 60000 | NULL | chen@corp.com | 2018-01-10 |
| 4 | Dia | Sales | 52000 | 3 | NULL | 2021-05-20 |
| 5 | Eli | HR | 48000 | NULL | eli@mail.org | 2022-09-01 |
| 6 | Fay | Eng | NULL | 1 | fay@corp.com | 2023-02-11 |

```sql
SELECT MIN(salary) AS lowest,
       MAX(salary) AS highest,
       SUM(salary) AS total,
       AVG(salary) AS average,
       AVG(COALESCE(salary, 0)) AS average_null_as_zero,
       MIN(hired)  AS first_hire
FROM employees;
```

Result:

| lowest | highest | total | average | average_null_as_zero | first_hire |
|---|---|---|---|---|---|
| 48000 | 90000 | 325000 | 65000 | 54166.67 | 2018-01-10 |

`AVG(salary)` = 325000 / 5 = 65000 (Fay's NULL is skipped). Treating NULL as 0 gives 325000 / 6 ≈ 54166.67.

## Interview Questions

> [!question]- How do aggregate functions handle NULL?
> SUM, AVG, MIN and MAX ignore NULLs; COUNT(col) ignores them too; only COUNT(*) counts every row.

> [!question]- Is AVG(col) the same as SUM(col) / COUNT(*)?
> Not when col has NULLs: AVG divides by COUNT(col), the number of non-NULL values, while COUNT(*) includes NULL rows.

> [!question]- What does SUM return when no rows match?
> NULL. Use COALESCE(SUM(amount), 0) if you need 0.

---
[[dbms-052-fundamentals-of-group-by|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-054-count-functions|Next →]]

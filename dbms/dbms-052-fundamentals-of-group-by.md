---
course: DBMS
kind: lesson
module: 7
module_name: "Aggregation and Analysis"
order: 52
title: "Fundamentals of GROUP BY"
difficulty: Basic
tags: [dbms, dbms-module-7]
status: todo
---
# Fundamentals of GROUP BY

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 7: Aggregation and Analysis</span>

> [!abstract] Concept
> `GROUP BY` splits rows into **groups that share the same values** in the listed columns, and the query then returns **one row per group**. Every column in `SELECT` must either be in `GROUP BY` or be wrapped in an aggregate.

## Key Points

- `GROUP BY dept` → one row per department; `GROUP BY dept, manager_id` → one row per combination.
- All NULLs in a grouping column form **one** group.
- MySQL's `ONLY_FULL_GROUP_BY` mode (default since 5.7) rejects non-aggregated columns that aren't grouped.
- `GROUP BY` doesn't guarantee output order; add `ORDER BY`.
- MySQL extension: `WITH ROLLUP` adds subtotal and grand-total rows.
- Logical order: `FROM → WHERE → GROUP BY → HAVING → SELECT`.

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
SELECT dept,
       COUNT(*)    AS headcount,
       AVG(salary) AS avg_salary
FROM employees
GROUP BY dept
ORDER BY dept;
```

Result:

| dept | headcount | avg_salary |
|---|---|---|
| Eng | 3 | 82500 |
| HR | 1 | 48000 |
| Sales | 2 | 56000 |

Eng's average is (90000 + 75000) / 2 = 82500: Fay's NULL salary is ignored by `AVG`, but she still counts in `COUNT(*)`.

## Interview Questions

> [!question]- Why does `SELECT dept, name, COUNT(*) FROM employees GROUP BY dept` fail in MySQL 8?
> name is neither grouped nor aggregated, so there are many possible names per group. ONLY_FULL_GROUP_BY rejects it; group by name too, aggregate it (e.g. GROUP_CONCAT), or remove it.

> [!question]- How does GROUP BY treat NULL values?
> All NULLs in the grouping column are placed in a single group.

> [!question]- Does GROUP BY sort the output?
> Not guaranteed (MySQL 8 removed implicit sorting). Always add ORDER BY if you need an order.

---
[[dbms-051-data-summarization|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-053-basic-aggregate-functions-min-max-sum-avg|Next →]]

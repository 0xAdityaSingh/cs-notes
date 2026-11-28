---
course: DBMS
kind: lesson
module: 7
module_name: "Aggregation and Analysis"
order: 51
title: "Data Summarization"
difficulty: Core
tags: [dbms, dbms-module-7]
status: todo
---
# Data Summarization

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 7: Aggregation and Analysis</span>

> [!abstract] Concept
> **Data summarization** turns many rows into a few meaningful numbers: totals, averages, counts and extremes, overall or **per group**. In SQL that's **aggregate functions** (`COUNT`, `SUM`, `AVG`, `MIN`, `MAX`) combined with `GROUP BY` to define the groups and `HAVING` to filter them.

## Key Points

- Without `GROUP BY`, an aggregate collapses the **whole table** into one row.
- With `GROUP BY`, you get **one row per group**.
- Aggregates ignore NULLs (except `COUNT(*)`, which counts rows).
- Filter rows before aggregating with `WHERE`; filter groups after with `HAVING`.
- Typical questions: revenue per month, orders per customer, average rating per product, top categories.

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
SELECT COUNT(*)    AS employees,
       COUNT(salary) AS with_salary,
       SUM(salary) AS payroll,
       MAX(salary) AS top_salary
FROM employees;
```

Result:

| employees | with_salary | payroll | top_salary |
|---|---|---|---|
| 6 | 5 | 325000 | 90000 |

```sql
SELECT dept, COUNT(*) AS headcount
FROM employees
GROUP BY dept
ORDER BY headcount DESC, dept;
```

Result:

| dept | headcount |
|---|---|
| Eng | 3 |
| Sales | 2 |
| HR | 1 |

## Interview Questions

> [!question]- What do aggregate functions do?
> They take a set of rows and return a single value: COUNT, SUM, AVG, MIN, MAX (and others like GROUP_CONCAT in MySQL).

> [!question]- What does an aggregate return without GROUP BY?
> A single row summarising the whole (filtered) table.

> [!question]- Name the clauses involved in summarizing data and their roles.
> WHERE filters rows before grouping, GROUP BY forms groups, aggregate functions compute per group, HAVING filters groups, ORDER BY sorts the summary.

---
[[dbms-050-non-referred-customers|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-052-fundamentals-of-group-by|Next →]]

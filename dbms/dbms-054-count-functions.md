---
course: DBMS
kind: lesson
module: 7
module_name: "Aggregation and Analysis"
order: 54
title: "COUNT Functions"
difficulty: Basic
tags: [dbms, dbms-module-7]
status: todo
---
# COUNT Functions

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 7: Aggregation and Analysis</span>

> [!abstract] Concept
> `COUNT` has three forms that answer three different questions: `COUNT(*)` counts **rows**, `COUNT(col)` counts rows where `col` is **not NULL**, and `COUNT(DISTINCT col)` counts **unique non-NULL values**.

## Key Points

- `COUNT(*)` includes rows full of NULLs; it's the row count.
- `COUNT(1)` behaves exactly like `COUNT(*)` (no performance difference in MySQL).
- `COUNT(col)` skips NULLs: a quick way to count filled-in values.
- `COUNT(DISTINCT a, b)` counts distinct combinations (MySQL).
- Conditional count: `SUM(col > 0)` in MySQL, or portable `COUNT(CASE WHEN col > 0 THEN 1 END)`.
- COUNT never returns NULL; an empty set gives 0.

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
SELECT COUNT(*)                AS all_rows,
       COUNT(email)            AS with_email,
       COUNT(DISTINCT dept)    AS departments,
       COUNT(manager_id)       AS have_manager,
       COUNT(CASE WHEN salary >= 60000 THEN 1 END) AS earning_60k_plus
FROM employees;
```

Result:

| all_rows | with_email | departments | have_manager | earning_60k_plus |
|---|---|---|---|---|
| 6 | 5 | 3 | 3 | 3 |

## Interview Questions

> [!question]- COUNT(*) vs COUNT(col) vs COUNT(DISTINCT col)?
> COUNT(*) counts all rows; COUNT(col) counts rows where col is not NULL; COUNT(DISTINCT col) counts unique non-NULL values of col.

> [!question]- Is COUNT(1) faster than COUNT(*)?
> No. MySQL treats them the same; both count rows.

> [!question]- How do you count only rows meeting a condition in one pass?
> COUNT(CASE WHEN cond THEN 1 END) (portable) or SUM(cond) in MySQL, since a boolean is 1 or 0.

---
[[dbms-053-basic-aggregate-functions-min-max-sum-avg|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-055-having-clause-basics-having-with-count|Next →]]

---
course: DBMS
kind: lesson
module: 7
module_name: "Aggregation and Analysis"
order: 55
title: "HAVING Clause (Basics, HAVING with COUNT)"
difficulty: Basic
tags: [dbms, dbms-module-7]
status: todo
---
# HAVING Clause (Basics, HAVING with COUNT)

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 7: Aggregation and Analysis</span>

> [!abstract] Concept
> `HAVING` filters **groups** after `GROUP BY` has formed them and aggregates have been computed. It's the "WHERE for groups": use it for conditions on aggregates such as `COUNT(*) > 1` or `SUM(amount) >= 1000`.

## Key Points

- Order: `WHERE` (rows) → `GROUP BY` → aggregates → `HAVING` (groups) → `SELECT`.
- `HAVING COUNT(*) >= 2`: groups with at least two rows; the classic duplicate finder.
- Put row-level conditions in `WHERE`: filtering early means less data to group.
- MySQL lets HAVING use SELECT aliases (`HAVING headcount > 1`); standard SQL requires repeating the aggregate.
- `HAVING` without `GROUP BY` treats the whole table as one group.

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
SELECT dept, COUNT(*) AS headcount, MAX(salary) AS top_salary
FROM employees
WHERE hired >= '2019-01-01'
GROUP BY dept
HAVING COUNT(*) >= 2;
```

Result:

| dept | headcount | top_salary |
|---|---|---|
| Eng | 3 | 90000 |

`WHERE` first removes Chen (hired 2018), leaving Sales with only Dia, so the Sales group fails `HAVING COUNT(*) >= 2`.

## Interview Questions

> [!question]- WHERE vs HAVING?
> WHERE filters rows before grouping and can't use aggregates; HAVING filters groups after aggregation and usually uses aggregates.

> [!question]- How do you find duplicate emails in a table?
> `SELECT email FROM t GROUP BY email HAVING COUNT(*) > 1;`

> [!question]- Why put non-aggregate conditions in WHERE instead of HAVING?
> WHERE removes rows before grouping, so less data is grouped and aggregated, and WHERE predicates can use indexes.

---
[[dbms-054-count-functions|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-056-first-login-analysis|Next →]]

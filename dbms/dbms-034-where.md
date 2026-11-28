---
course: DBMS
kind: lesson
module: 6
module_name: "Querying Essentials"
order: 34
title: "WHERE"
difficulty: Basic
tags: [dbms, dbms-module-6]
status: todo
---
# WHERE

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 6: Querying Essentials</span>

> [!abstract] Concept
> `WHERE` keeps only the rows for which a condition is **TRUE**. Rows where the condition is FALSE **or UNKNOWN** (because of NULL) are dropped. It runs right after `FROM`, before grouping and before `SELECT`.

## Key Points

- Syntax: `SELECT ... FROM t WHERE condition;`.
- Combine conditions with `AND`, `OR`, `NOT`; use parentheses to make precedence explicit.
- Comparisons with NULL give UNKNOWN, so `salary > 50000` silently skips NULL salaries.
- Can't contain aggregates (`WHERE COUNT(*) > 1` is an error): use `HAVING`.
- Can't reference SELECT aliases; repeat the expression instead.
- Filtering on indexed columns lets the database avoid scanning the whole table.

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
SELECT name, salary
FROM employees
WHERE salary > 55000;
```

Result:

| name | salary |
|---|---|
| Asha | 90000 |
| Ben | 75000 |
| Chen | 60000 |

Fay (NULL salary) is not returned: `NULL > 55000` is UNKNOWN, not TRUE.

## Interview Questions

> [!question]- What happens to rows where the WHERE condition evaluates to NULL?
> They're filtered out. WHERE keeps only rows where the condition is TRUE; FALSE and UNKNOWN (NULL) are both discarded.

> [!question]- Why does `WHERE COUNT(*) > 2` fail?
> WHERE is evaluated per row before grouping, so aggregates don't exist yet. Use HAVING to filter groups.

> [!question]- WHERE vs HAVING?
> WHERE filters individual rows before GROUP BY; HAVING filters groups after aggregation and can use aggregate functions.

---
[[dbms-033-select-and-from|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-035-comparison-operators|Next →]]

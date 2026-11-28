---
course: DBMS
kind: lesson
module: 6
module_name: "Querying Essentials"
order: 33
title: "SELECT AND FROM"
difficulty: Basic
tags: [dbms, dbms-module-6]
status: todo
---
# SELECT AND FROM

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 6: Querying Essentials</span>

> [!abstract] Concept
> `SELECT` chooses **which columns** (or computed expressions) appear in the result, and `FROM` names **which table** they come from. They're the minimum for any query: everything else narrows, groups or orders what these two produce.

## Key Points

- `SELECT *` returns every column; fine for exploring, avoid in production code (fetches extra data, breaks when columns change).
- List columns explicitly: `SELECT name, dept FROM employees;`.
- Expressions are allowed: `SELECT name, salary / 1000 AS salary_k`.
- Column order in the result follows the order in the SELECT list.
- `FROM` can be a table, a view, a subquery (derived table) or a join of several tables.
- MySQL allows `SELECT 1 + 1;` with no FROM (SQL standard uses `FROM DUAL`).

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
SELECT name, dept, salary
FROM employees;
```

Result:

| name | dept | salary |
|---|---|---|
| Asha | Eng | 90000 |
| Ben | Eng | 75000 |
| Chen | Sales | 60000 |
| Dia | Sales | 52000 |
| Eli | HR | 48000 |
| Fay | Eng | NULL |

## Interview Questions

> [!question]- Why avoid SELECT * in application code?
> It transfers columns you don't need, prevents covering-index optimisations, and silently changes the result shape when someone adds or reorders columns.

> [!question]- Can SELECT return values that aren't stored columns?
> Yes: expressions, constants, function calls and aliases, e.g. `SELECT name, salary * 12 AS yearly`.

> [!question]- What does FROM accept besides a table name?
> A view, a derived table (subquery in parentheses with an alias), or several tables combined with joins.

---
[[dbms-032-query-fundamentals|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-034-where|Next →]]

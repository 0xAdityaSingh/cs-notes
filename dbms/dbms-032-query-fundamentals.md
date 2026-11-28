---
course: DBMS
kind: lesson
module: 6
module_name: "Querying Essentials"
order: 32
title: "Query Fundamentals"
difficulty: Basic
tags: [dbms, dbms-module-6]
status: todo
---
# Query Fundamentals

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 6: Querying Essentials</span>

> [!abstract] Concept
> A SQL query **describes the result you want**, not the steps to get it. You name the table, the rows to keep, the columns to show and the order, and the database's **optimizer** decides how to fetch them. The clauses are written in one order but **logically evaluated in another**, which explains most "why doesn't this alias work?" errors.

## Key Points

- Written order: `SELECT → FROM → WHERE → GROUP BY → HAVING → ORDER BY → LIMIT`.
- Logical order: `FROM → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT`.
- `WHERE` runs before `SELECT`, so it **can't use column aliases**; `ORDER BY` runs after, so it **can**.
- `WHERE` filters rows; `HAVING` filters groups (after aggregation).
- A query result is itself a table, which is why queries can be nested (subqueries) and combined.
- Keywords are case-insensitive; end statements with `;`. String literals use single quotes.

## Example

```mermaid
flowchart LR
    A[FROM / JOIN] --> B[WHERE] --> C[GROUP BY] --> D[HAVING] --> E[SELECT] --> F[DISTINCT] --> G[ORDER BY] --> H[LIMIT]
```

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
SELECT name, salary * 12 AS yearly
FROM employees
WHERE dept = 'Eng'
ORDER BY yearly DESC;
```

Result:

| name | yearly |
|---|---|
| Asha | 1080000 |
| Ben | 900000 |
| Fay | NULL |

`ORDER BY yearly` works because ordering happens after `SELECT` creates the alias. Fay's NULL salary gives a NULL yearly value, which sorts last in descending order.

## Interview Questions

> [!question]- In what order are the clauses of a SELECT query evaluated?
> FROM (and joins), WHERE, GROUP BY, HAVING, SELECT, DISTINCT, ORDER BY, LIMIT. The written order is different: SELECT comes first on paper.

> [!question]- Why can't you use a SELECT alias in WHERE?
> WHERE is evaluated before SELECT, so the alias doesn't exist yet. Repeat the expression, or wrap the query in a subquery or CTE. ORDER BY can use aliases because it runs after SELECT.

> [!question]- Is SQL procedural or declarative?
> Declarative: you specify what result you want, and the optimizer chooses the execution plan (indexes, join order, algorithms).

---
[[dbms-031-interview-exercise|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-033-select-and-from|Next →]]

---
course: DBMS
kind: lesson
module: 6
module_name: "Querying Essentials"
order: 38
title: "ORDER BY and LIMIT"
difficulty: Basic
tags: [dbms, dbms-module-6]
status: todo
---
# ORDER BY and LIMIT

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 6: Querying Essentials</span>

> [!abstract] Concept
> `ORDER BY` sorts the result by one or more expressions, ascending (`ASC`, default) or descending (`DESC`). `LIMIT n` keeps only the first n rows, and `LIMIT n OFFSET m` skips m rows first: the basis of top-N queries and pagination.

## Key Points

- Without `ORDER BY`, row order is **not guaranteed**, even if it looks stable.
- Multiple keys: `ORDER BY dept ASC, salary DESC` sorts by dept, then salary within each dept.
- MySQL sorts NULLs **first** in ASC and **last** in DESC.
- `ORDER BY` can use aliases and column positions (`ORDER BY 2`), though positions are fragile.
- `LIMIT 10 OFFSET 20` (or MySQL's `LIMIT 20, 10`) returns rows 21–30.
- Large OFFSETs are slow (rows are still read and discarded); keyset pagination (`WHERE id > last_seen`) scales better.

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
FROM employees
ORDER BY dept ASC, salary DESC
LIMIT 4;
```

Result:

| name | dept | salary |
|---|---|---|
| Asha | Eng | 90000 |
| Ben | Eng | 75000 |
| Fay | Eng | NULL |
| Eli | HR | 48000 |

## Interview Questions

> [!question]- Is the order of rows guaranteed without ORDER BY?
> No. The database may return rows in any order (it depends on the plan, indexes, parallelism). Always use ORDER BY when order matters.

> [!question]- How do you get the second page of 10 results?
> `ORDER BY <key> LIMIT 10 OFFSET 10`. For deep pages, keyset pagination (`WHERE id > :last_id ORDER BY id LIMIT 10`) is faster.

> [!question]- Where do NULLs go in ORDER BY in MySQL?
> First for ascending order, last for descending. To force NULLs last in ascending order use `ORDER BY col IS NULL, col`.

---
[[dbms-037-arithmetic-operators|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-039-distinct-and-as-aliases|Next →]]

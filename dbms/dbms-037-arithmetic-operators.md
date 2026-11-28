---
course: DBMS
kind: lesson
module: 6
module_name: "Querying Essentials"
order: 37
title: "Arithmetic Operators"
difficulty: Basic
tags: [dbms, dbms-module-6]
status: todo
---
# Arithmetic Operators

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 6: Querying Essentials</span>

> [!abstract] Concept
> **Arithmetic operators** (`+ - * / %`, plus MySQL's `DIV`) compute new values from columns, either in `SELECT` (derived columns) or inside conditions. Any arithmetic involving NULL returns NULL.

## Key Points

- `/` always returns a decimal in MySQL (`7 / 2 = 3.5000`); `DIV` does integer division (`7 DIV 2 = 3`).
- `%` or `MOD()` gives the remainder; useful for odd/even checks (`id % 2 = 1`).
- Division by zero returns NULL in MySQL (with a warning), not an error, unless strict mode forbids it in writes.
- `NULL + 5` is NULL: wrap nullable columns with `COALESCE(col, 0)` when you mean zero.
- Apply arithmetic to the constant, not the column, in WHERE (`salary > 60000 / 12`, not `salary * 12 > 60000`) so indexes stay usable.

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
SELECT name,
       salary + 5000         AS with_bonus,
       salary * 1.10         AS raised,
       COALESCE(salary, 0) * 12 AS yearly_or_zero
FROM employees;
```

Result:

| name | with_bonus | raised | yearly_or_zero |
|---|---|---|---|
| Asha | 95000 | 99000 | 1080000 |
| Ben | 80000 | 82500 | 900000 |
| Chen | 65000 | 66000 | 720000 |
| Dia | 57000 | 57200 | 624000 |
| Eli | 53000 | 52800 | 576000 |
| Fay | NULL | NULL | 0 |

Fay's NULL salary makes `with_bonus` and `raised` NULL; `COALESCE` turns it into 0 first.

## Interview Questions

> [!question]- What is `7 / 2` vs `7 DIV 2` in MySQL?
> `7 / 2` is 3.5000 (decimal division); `7 DIV 2` is 3 (integer division).

> [!question]- What is `salary + 1000` when salary is NULL?
> NULL. Any arithmetic with NULL yields NULL; use COALESCE(salary, 0) if NULL should count as zero.

> [!question]- Why is `WHERE price * 1.18 > 1000` worse than `WHERE price > 1000 / 1.18`?
> Applying a function or expression to the column prevents the optimizer from using an index on price; moving the math to the constant side keeps the predicate sargable.

---
[[dbms-036-logical-operators|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-038-order-by-and-limit|Next →]]

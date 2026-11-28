---
course: DBMS
kind: lesson
module: 6
module_name: "Querying Essentials"
order: 35
title: "Comparison Operators"
difficulty: Basic
tags: [dbms, dbms-module-6]
status: todo
---
# Comparison Operators

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 6: Querying Essentials</span>

> [!abstract] Concept
> **Comparison operators** compare two values and return TRUE, FALSE or UNKNOWN (NULL). They're the building blocks of `WHERE`, `HAVING` and `JOIN ... ON` conditions.

## Key Points

- `=` equal, `<>` or `!=` not equal, `<`, `>`, `<=`, `>=`.
- Strings compare by **collation**: MySQL's default collations are case-insensitive (`'eng' = 'Eng'` is TRUE).
- Dates compare chronologically: `hired >= '2021-01-01'`.
- Any comparison with NULL (even `NULL = NULL`) is UNKNOWN; use `IS NULL`.
- MySQL's NULL-safe equal `<=>` returns TRUE for `NULL <=> NULL`.
- Comparing mismatched types triggers implicit conversion (`'10' = 10` is TRUE in MySQL), which can also disable index use.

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
SELECT name, hired
FROM employees
WHERE hired >= '2021-01-01';
```

Result:

| name | hired |
|---|---|
| Dia | 2021-05-20 |
| Eli | 2022-09-01 |
| Fay | 2023-02-11 |

## Interview Questions

> [!question]- What does `NULL = NULL` return?
> UNKNOWN (NULL), not TRUE. Use `IS NULL`, or MySQL's NULL-safe operator `<=>`, which returns TRUE for two NULLs.

> [!question]- Is `<>` the same as `!=`?
> Yes in MySQL. `<>` is the SQL-standard spelling.

> [!question]- Why can `WHERE phone = 9876543210` be slow when phone is a VARCHAR column?
> The number forces MySQL to convert every phone string to a number before comparing, so an index on phone can't be used. Compare with a string literal instead.

---
[[dbms-034-where|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-036-logical-operators|Next →]]

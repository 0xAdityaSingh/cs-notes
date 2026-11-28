---
course: DBMS
kind: lesson
module: 6
module_name: "Querying Essentials"
order: 45
title: "BETWEEN and NOT BETWEEN"
difficulty: Basic
tags: [dbms, dbms-module-6]
status: todo
---
# BETWEEN and NOT BETWEEN

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 6: Querying Essentials</span>

> [!abstract] Concept
> `BETWEEN low AND high` keeps values in an **inclusive** range (both ends included). `NOT BETWEEN` keeps values outside it. It works for numbers, strings and dates, but date-time columns need care at the upper end.

## Key Points

- `x BETWEEN 10 AND 20` ≡ `x >= 10 AND x <= 20`.
- The low bound must come first: `BETWEEN 20 AND 10` matches nothing.
- `NOT BETWEEN` ≡ `x < low OR x > high`; NULLs match neither.
- With DATETIME, `BETWEEN '2024-01-01' AND '2024-01-31'` misses times after midnight on the 31st; prefer `>= '2024-01-01' AND < '2024-02-01'`.
- String ranges follow the collation (alphabetical).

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
WHERE salary BETWEEN 52000 AND 75000;
```

Result:

| name | salary |
|---|---|
| Ben | 75000 |
| Chen | 60000 |
| Dia | 52000 |

```sql
SELECT name, salary
FROM employees
WHERE salary NOT BETWEEN 52000 AND 75000;
```

Result:

| name | salary |
|---|---|
| Asha | 90000 |
| Eli | 48000 |

Both bounds (52000 and 75000) are included in the first result. Fay's NULL salary appears in neither.

## Interview Questions

> [!question]- Is BETWEEN inclusive or exclusive?
> Inclusive on both ends: `BETWEEN 1 AND 5` includes 1 and 5.

> [!question]- What's the pitfall of BETWEEN with DATETIME columns?
> The upper bound '2024-01-31' means midnight at the start of the 31st, so later times that day are excluded. Use a half-open range with `<` on the next day.

> [!question]- Does `NOT BETWEEN` return rows where the value is NULL?
> No. Both BETWEEN and NOT BETWEEN are UNKNOWN for NULL, so those rows are filtered out.

---
[[dbms-044-is-null-vs-is-not-null-in-and-not-in|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-046-like-and-not-like|Next →]]

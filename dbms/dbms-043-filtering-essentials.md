---
course: DBMS
kind: lesson
module: 6
module_name: "Querying Essentials"
order: 43
title: "Filtering Essentials"
difficulty: Core
tags: [dbms, dbms-module-6]
status: todo
---
# Filtering Essentials

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 6: Querying Essentials</span>

> [!abstract] Concept
> Most real queries are mostly **filters**. Beyond plain comparisons, SQL has dedicated predicates for common needs: **NULL checks** (`IS NULL`), **set membership** (`IN`), **ranges** (`BETWEEN`) and **text patterns** (`LIKE`). Knowing their NULL behaviour and index friendliness is what separates correct filters from subtly wrong ones.

## Key Points

- `IS NULL` / `IS NOT NULL`: the only correct way to test for NULL.
- `IN (a, b, c)`: shorthand for `= a OR = b OR = c`.
- `BETWEEN x AND y`: inclusive range, `>= x AND <= y`.
- `LIKE 'pat%'`: pattern match; a leading `%` prevents index use.
- Every `NOT` version (`NOT IN`, `NOT BETWEEN`, `NOT LIKE`) still drops NULLs, and `NOT IN` with a NULL in the list returns nothing.
- Prefer sargable filters (column on its own on one side) so indexes can be used.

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
SELECT name, dept, email
FROM employees
WHERE dept IN ('Eng', 'Sales')
  AND email LIKE '%@corp.com'
  AND hired BETWEEN '2019-01-01' AND '2021-12-31';
```

Result:

| name | dept | email |
|---|---|---|
| Asha | Eng | asha@corp.com |
| Ben | Eng | ben@corp.com |

## Interview Questions

> [!question]- Which filter predicates does SQL offer beyond comparison operators?
> IS [NOT] NULL, [NOT] IN, [NOT] BETWEEN, [NOT] LIKE (plus EXISTS and regular expressions with REGEXP in MySQL).

> [!question]- What does sargable mean?
> Search-ARGument-ABLE: a predicate the optimizer can answer with an index seek, typically `column <op> constant` without wrapping the column in a function or expression.

> [!question]- Why might `WHERE YEAR(hired) = 2021` be slow?
> Wrapping the column in a function prevents an index on hired from being used. Rewrite it as a range: `hired >= '2021-01-01' AND hired < '2022-01-01'`.

---
[[dbms-042-odd-non-boring-movies|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-044-is-null-vs-is-not-null-in-and-not-in|Next →]]

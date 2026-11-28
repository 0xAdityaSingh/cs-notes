---
course: DBMS
kind: lesson
module: 6
module_name: "Querying Essentials"
order: 39
title: "DISTINCT and AS (Aliases)"
difficulty: Basic
tags: [dbms, dbms-module-6]
status: todo
---
# DISTINCT and AS (Aliases)

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 6: Querying Essentials</span>

> [!abstract] Concept
> `DISTINCT` removes **duplicate rows** from the result. `AS` gives a column or table an **alias**, a temporary name used in the output (column aliases) or to shorten references (table aliases).

## Key Points

- `DISTINCT` applies to the **whole selected row**, not just the first column.
- `DISTINCT` treats all NULLs as equal, so it keeps one NULL.
- `COUNT(DISTINCT col)` counts unique non-NULL values.
- Column alias: `salary * 12 AS yearly`; quote with backticks if it has spaces (`` AS `yearly pay` ``).
- Table alias: `FROM employees AS e` (the `AS` is optional), required for self joins.
- `DISTINCT` can force a sort or hash step; don't add it to hide duplicate rows caused by a bad join.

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
SELECT DISTINCT dept AS department
FROM employees
ORDER BY department;
```

Result:

| department |
|---|
| Eng |
| HR |
| Sales |

```sql
SELECT DISTINCT dept, manager_id
FROM employees
ORDER BY dept, manager_id;
```

Result:

| dept | manager_id |
|---|---|
| Eng | NULL |
| Eng | 1 |
| HR | NULL |
| Sales | NULL |
| Sales | 3 |

The second query keeps one row per **combination** of dept and manager_id, including the NULL combinations.

## Interview Questions

> [!question]- Does DISTINCT apply to one column or the whole row?
> The whole selected row: `SELECT DISTINCT a, b` returns unique (a, b) pairs.

> [!question]- How does DISTINCT treat NULLs?
> As equal to each other, so multiple NULLs collapse into a single NULL row.

> [!question]- Why is adding DISTINCT to fix duplicate join results a smell?
> The duplicates usually mean a join condition is missing or a one-to-many relationship was misunderstood; DISTINCT hides the bug and adds a costly deduplication step.

---
[[dbms-038-order-by-and-limit|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-040-big-countries|Next →]]

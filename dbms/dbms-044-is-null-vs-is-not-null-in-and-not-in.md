---
course: DBMS
kind: lesson
module: 6
module_name: "Querying Essentials"
order: 44
title: "IS NULL vs. IS NOT NULL, IN, and NOT IN"
difficulty: Basic
tags: [dbms, dbms-module-6]
status: todo
---
# IS NULL vs. IS NOT NULL, IN, and NOT IN

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 6: Querying Essentials</span>

> [!abstract] Concept
> `IS NULL` / `IS NOT NULL` test for missing values, since `= NULL` never matches. `IN` / `NOT IN` test membership in a list or subquery. `NOT IN` hides a notorious trap: if the list contains a NULL, **no rows are returned**.

## Key Points

- `WHERE manager_id IS NULL` finds rows with no manager; `= NULL` finds nothing.
- `IN (1, 2, 3)` = `= 1 OR = 2 OR = 3`; a NULL in an IN list is harmless (it just never matches).
- `x NOT IN (1, NULL)` = `x <> 1 AND x <> NULL` → `... AND UNKNOWN` → never TRUE.
- `NOT IN (subquery)` breaks the same way if the subquery returns any NULL; use `NOT EXISTS` or filter NULLs out.
- `NOT IN` also skips rows where `x` itself is NULL.
- MySQL's `IFNULL(col, v)` / standard `COALESCE(col, v)` replace NULLs with a default.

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
SELECT name, manager_id
FROM employees
WHERE manager_id IS NULL;
```

Result:

| name | manager_id |
|---|---|
| Asha | NULL |
| Chen | NULL |
| Eli | NULL |

```sql
SELECT name, manager_id
FROM employees
WHERE manager_id NOT IN (1, NULL);
```

Result:

*(empty result: no rows returned)*

The second query returns **nothing**: for Dia (manager 3), `3 <> NULL` is UNKNOWN, which makes the whole `AND` chain UNKNOWN. The intended query is `WHERE manager_id <> 1 OR manager_id IS NULL`.

## Interview Questions

> [!question]- Why does `WHERE col = NULL` return no rows?
> Comparing anything with NULL yields UNKNOWN, never TRUE. Use `col IS NULL`.

> [!question]- Why can `NOT IN (subquery)` return an empty result unexpectedly?
> If the subquery returns a NULL, `x NOT IN (...)` expands to `... AND x <> NULL`, which is never TRUE. Use NOT EXISTS, or add `WHERE col IS NOT NULL` inside the subquery.

> [!question]- How do you include NULL rows when filtering with NOT IN?
> Add an explicit OR: `WHERE status NOT IN ('a', 'b') OR status IS NULL`.

---
[[dbms-043-filtering-essentials|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-045-between-and-not-between|Next →]]

---
course: DBMS
kind: lesson
module: 6
module_name: "Querying Essentials"
order: 46
title: "LIKE and NOT LIKE"
difficulty: Basic
tags: [dbms, dbms-module-6]
status: todo
---
# LIKE and NOT LIKE

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 6: Querying Essentials</span>

> [!abstract] Concept
> `LIKE` matches text against a **pattern** with two wildcards: `%` (any sequence of characters, including none) and `_` (exactly one character). `NOT LIKE` keeps non-matching rows. In MySQL, `LIKE` is **case-insensitive** under the default collations.

## Key Points

- `'A%'` starts with A, `'%son'` ends with son, `'%an%'` contains an, `'_a%'` has a as the 2nd character.
- Escape a literal `%` or `_` with backslash (`'50\\%'`) or a custom `ESCAPE` character.
- A **leading** wildcard (`'%x'`) prevents index range scans; `'x%'` can use an index.
- `NOT LIKE` and `LIKE` both skip NULL values.
- For complex patterns MySQL has `REGEXP` / `REGEXP_LIKE()`; for word search, full-text indexes.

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
SELECT name, email
FROM employees
WHERE email LIKE '%@corp.com';
```

Result:

| name | email |
|---|---|
| Asha | asha@corp.com |
| Ben | ben@corp.com |
| Chen | chen@corp.com |
| Fay | fay@corp.com |

```sql
SELECT name
FROM employees
WHERE name LIKE '_e%';
```

Result:

| name |
|---|
| Ben |

The second pattern means "second letter is e". Dia's NULL email is excluded from the first query.

## Interview Questions

> [!question]- What do % and _ mean in LIKE?
> % matches any sequence of zero or more characters; _ matches exactly one character.

> [!question]- Why is `LIKE '%term'` slow on large tables?
> A leading wildcard means the index on the column can't be used to narrow the search, so every row must be checked. Patterns with a fixed prefix (`'term%'`) can use an index.

> [!question]- How do you search for a literal underscore?
> Escape it: `LIKE '%\\_%'`, or `LIKE '%!_%' ESCAPE '!'`.

---
[[dbms-045-between-and-not-between|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-047-filter-records-excluding-a-specific-pattern|Next →]]

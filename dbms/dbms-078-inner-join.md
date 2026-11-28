---
course: DBMS
kind: lesson
module: 9
module_name: "SQL Joins"
order: 78
title: "INNER JOIN"
difficulty: Basic
tags: [dbms, dbms-module-9]
status: todo
---
# INNER JOIN

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Concept
> An **INNER JOIN** returns only the rows where the join condition is true in **both** tables. Rows without a partner on the other side are dropped. It's the default join: plain `JOIN` means `INNER JOIN`.

## Key Points

- Keeps matches only; unmatched rows from either side disappear.
- `JOIN` and `INNER JOIN` are the same.
- `NULL` keys never match (`NULL = NULL` is not true), so rows with NULL foreign keys are dropped.
- Order of tables doesn't change the result (only column order).
- Can multiply rows: one-to-many relationships repeat the "one" side for each match.
- Joining on indexed keys (primary/foreign keys) keeps it fast.

## Example

`employees`

| emp_id | name | dept_id | manager_id |
|---|---|---|---|
| 1 | Asha | 10 | NULL |
| 2 | Ravi | 20 | 1 |
| 3 | Meera | NULL | 1 |
| 4 | John | 30 | 2 |

`departments`

| dept_id | dept_name |
|---|---|
| 10 | Engineering |
| 20 | Sales |
| 40 | HR |

Meera has no department, John's department (30) doesn't exist, and nobody works in HR (40).

```sql
SELECT e.name, d.dept_name
FROM employees e
INNER JOIN departments d ON e.dept_id = d.dept_id;
```

| name | dept_name |
|---|---|
| Asha | Engineering |
| Ravi | Sales |

Meera (NULL department), John (department 30 doesn't exist) and HR (no employees) are all dropped.

## Interview Questions

> [!question]- What does an INNER JOIN return?
> Only the rows where the join condition matches in both tables.

> [!question]- Do rows with NULL in the join column match each other in an INNER JOIN?
> No. NULL = NULL evaluates to unknown, so such rows are never matched and are dropped.

> [!question]- Is `JOIN` different from `INNER JOIN`?
> No, JOIN without a qualifier is an INNER JOIN.

---
[[dbms-077-left-join|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-079-full-outer-join|Next →]]

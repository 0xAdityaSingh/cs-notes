---
course: DBMS
kind: lesson
module: 6
module_name: "Querying Essentials"
order: 36
title: "Logical Operators"
difficulty: Basic
tags: [dbms, dbms-module-6]
status: todo
---
# Logical Operators

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 6: Querying Essentials</span>

> [!abstract] Concept
> **Logical operators** combine conditions: `AND` (both true), `OR` (at least one true) and `NOT` (negate). SQL uses **three-valued logic**, TRUE / FALSE / UNKNOWN, so NULLs change the usual truth tables.

## Key Points

- Precedence: `NOT` > `AND` > `OR`. `a OR b AND c` means `a OR (b AND c)`; add parentheses.
- `TRUE AND UNKNOWN` = UNKNOWN; `FALSE AND UNKNOWN` = FALSE.
- `TRUE OR UNKNOWN` = TRUE; `FALSE OR UNKNOWN` = UNKNOWN.
- `NOT UNKNOWN` = UNKNOWN, so `NOT (salary > 50000)` still skips NULL salaries.
- MySQL also accepts `&&`, `||` and `!`, but `||` means string concatenation in some modes; prefer the keywords.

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
WHERE dept = 'Eng' AND (salary >= 80000 OR manager_id IS NOT NULL);
```

Result:

| name | dept | salary |
|---|---|---|
| Asha | Eng | 90000 |
| Ben | Eng | 75000 |
| Fay | Eng | NULL |

Without the parentheses, `AND` would bind first and every manager-reporting employee from any department would be returned.

| A | B | A AND B | A OR B |
|---|---|---|---|
| TRUE | UNKNOWN | UNKNOWN | TRUE |
| FALSE | UNKNOWN | FALSE | UNKNOWN |
| UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |

## Interview Questions

> [!question]- What is the precedence of AND, OR and NOT?
> NOT binds tightest, then AND, then OR. Use parentheses whenever you mix AND and OR.

> [!question]- What is `FALSE AND NULL`?
> FALSE: if either side is FALSE, AND is FALSE regardless of the other side.

> [!question]- Does `WHERE NOT (salary > 50000)` return rows with NULL salary?
> No. `salary > 50000` is UNKNOWN for NULL, and NOT UNKNOWN is still UNKNOWN, so those rows are filtered out.

---
[[dbms-035-comparison-operators|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-037-arithmetic-operators|Next →]]

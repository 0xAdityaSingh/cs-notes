---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 100
title: "Students Enrolled in Non-Existent Departments"
difficulty: Basic
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Students Enrolled in Non-Existent Departments

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> Find the students whose `department_id` refers to a department that **doesn't exist** in `Departments`. Return their `id` and `name`.
> - A `NULL` `department_id` means "not assigned yet", not a missing department; don't report those students.

## Tables

**Departments**

| column | type | notes |
|---|---|---|
| id | INT | primary key |
| name | VARCHAR(30) |  |

**Students**

| column | type | notes |
|---|---|---|
| id | INT | primary key |
| name | VARCHAR(30) |  |
| department_id | INT | nullable, not enforced |

## Example

**Departments**

| id | name |
|---|---|
| 1 | Electrical |
| 7 | Computer |
| 13 | Business |

**Students**

| id | name | department_id |
|---|---|---|
| 23 | Alice | 1 |
| 1 | Bob | 7 |
| 5 | Jennifer | 13 |
| 2 | John | 14 |
| 4 | Jasmine | 77 |
| 3 | Steve | 74 |
| 6 | Luis | 1 |
| 8 | Jonathan | 7 |
| 7 | Daiana | 33 |
| 11 | Madelynn | 1 |
| 9 | Ravi | NULL |

**Output**

| id | name |
|---|---|
| 2 | John |
| 7 | Daiana |
| 4 | Jasmine |
| 3 | Steve |

Departments 14, 77, 74 and 33 don't exist. Ravi has no department yet, so he isn't reported.

## Hints

> [!tip]- Hint 1
> This is an anti-join: students with **no matching** department row.

> [!tip]- Hint 2
> After the `LEFT JOIN`, `d.id IS NULL` also matches Ravi, whose `department_id` is `NULL`. Add `s.department_id IS NOT NULL`.

## Approach

> [!note]- Approach
> `Students LEFT JOIN Departments ON d.id = s.department_id`, then keep rows where `d.id IS NULL` (no department found) **and** `s.department_id IS NOT NULL` (a department was actually referenced). This is exactly the kind of orphan row a `FOREIGN KEY` constraint would have prevented.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT s.id, s.name
> FROM Students s
> LEFT JOIN Departments d ON d.id = s.department_id
> WHERE d.id IS NULL
>   AND s.department_id IS NOT NULL;
> ```

---
[[dbms-099-inactive-customers|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-101-low-bonus-employees|Next →]]

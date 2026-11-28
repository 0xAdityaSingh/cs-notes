---
course: DBMS
kind: practice
module: 14
module_name: "Window Functions"
order: 188
title: "Top 3 Salaries per Department"
difficulty: Pro
tags: [dbms, dbms-module-14, sql-practice]
status: todo
---
# Top 3 Salaries per Department

<span class="badge pro">Pro</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 14: Window Functions</span>

> [!abstract] Problem
> Find employees who earn one of the **top three distinct salaries** in their department. Return `department`, `employee` and `salary` in any order. If two people share a salary, both count, and the next salary is still "the next distinct salary".

## Tables

**employee**

| column | type | notes |
|---|---|---|
| id | INT | primary key |
| name | VARCHAR | |
| salary | INT | |
| department_id | INT | foreign key → department.id |

**department**

| column | type | notes |
|---|---|---|
| id | INT | primary key |
| name | VARCHAR | |

## Example

**Input:** employee

| id | name | salary | department_id |
|---|---|---|---|
| 1 | Ira | 85 | 1 |
| 2 | Jon | 80 | 2 |
| 3 | Kai | 60 | 2 |
| 4 | Lea | 90 | 1 |
| 5 | Mo | 69 | 1 |
| 6 | Nia | 85 | 1 |
| 7 | Oz | 70 | 1 |

**department**

| id | name |
|---|---|
| 1 | IT |
| 2 | Sales |

**Output:**

| department | employee | salary |
|---|---|---|
| IT | Lea | 90 |
| IT | Ira | 85 |
| IT | Nia | 85 |
| IT | Oz | 70 |
| Sales | Jon | 80 |
| Sales | Kai | 60 |

IT's distinct salaries are 90, 85, 70, 69: the top three are 90, 85 (twice) and 70.

## Hints

> [!tip]- Hint 1
> "Top three distinct salaries" means ties share a position and don't use up extra positions: which ranking function does that?

> [!tip]- Hint 2
> Compute `DENSE_RANK()` per department by salary descending, then keep ranks 1–3.

## Approach

> [!note]- Approach
> `DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary DESC)` gives tied salaries the same rank without gaps. Join to `department` for the name and keep rows with rank ≤ 3. `RANK` would be wrong (a tie at #2 would skip #3), and so would `ROW_NUMBER` (it would drop one of the tied employees).

## Solution

> [!success]- SQL (MySQL)
> ```sql
> WITH ranked AS (
>     SELECT e.name, e.salary, d.name AS department,
>            DENSE_RANK() OVER (PARTITION BY e.department_id ORDER BY e.salary DESC) AS rnk
>     FROM employee e
>     JOIN department d ON d.id = e.department_id
> )
> SELECT department, name AS employee, salary
> FROM ranked
> WHERE rnk <= 3;
> ```

---
[[dbms-187-find-the-largest-window-between-user-visits|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-189-top-ratings-in-feb-2020|Next →]]

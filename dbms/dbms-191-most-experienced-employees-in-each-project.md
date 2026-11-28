---
course: DBMS
kind: practice
module: 14
module_name: "Window Functions"
order: 191
title: "Most Experienced Employees in Each Project"
difficulty: Core
tags: [dbms, dbms-module-14, sql-practice]
status: todo
---
# Most Experienced Employees in Each Project

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 14: Window Functions</span>

> [!abstract] Problem
> For each project, report the employee(s) with the **most years of experience**. If several employees tie for the most, report all of them. Return `project_id` and `employee_id` in any order.

## Tables

**project**

| column | type | notes |
|---|---|---|
| project_id | INT | |
| employee_id | INT | (project_id, employee_id) is the primary key |

**employee**

| column | type | notes |
|---|---|---|
| employee_id | INT | primary key |
| name | VARCHAR | |
| experience_years | INT | |

## Example

**Input:** project

| project_id | employee_id |
|---|---|
| 1 | 1 |
| 1 | 2 |
| 1 | 3 |
| 2 | 1 |
| 2 | 4 |

**employee**

| employee_id | name | experience_years |
|---|---|---|
| 1 | Khaled | 3 |
| 2 | Ali | 2 |
| 3 | John | 3 |
| 4 | Doe | 2 |

**Output:**

| project_id | employee_id |
|---|---|
| 1 | 1 |
| 1 | 3 |
| 2 | 1 |

Project 1: Khaled and John tie at 3 years, so both are returned.

## Hints

> [!tip]- Hint 1
> Ties must all be kept, so `ROW_NUMBER` is the wrong tool.

> [!tip]- Hint 2
> `RANK()` (or `DENSE_RANK()`) per project ordered by experience descending, then keep rank 1.

## Approach

> [!note]- Approach
> Join `project` to `employee`, rank employees within each project by `experience_years DESC` using `RANK()`, and keep rows ranked 1. Every employee tied for the maximum gets rank 1.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> WITH ranked AS (
>     SELECT p.project_id, p.employee_id,
>            RANK() OVER (PARTITION BY p.project_id ORDER BY e.experience_years DESC) AS rnk
>     FROM project p
>     JOIN employee e ON e.employee_id = p.employee_id
> )
> SELECT project_id, employee_id
> FROM ranked
> WHERE rnk = 1;
> ```

---
[[dbms-190-find-continuous-ranges-in-logs|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-192-most-recent-three-orders-for-each-customer|Next →]]

---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 96
title: "Average Experience by Project"
difficulty: Basic
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Average Experience by Project

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> For each project, report the **average experience** (in years) of its employees, rounded to **2 decimal places**.
> - Ignore project rows whose employee isn't in the `Employee` table.

## Tables

**Project**

| column | type | notes |
|---|---|---|
| project_id | INT |  |
| employee_id | INT | references Employee (not enforced) |

**Employee**

| column | type | notes |
|---|---|---|
| employee_id | INT | primary key |
| name | VARCHAR(30) |  |
| experience_years | INT |  |

## Example

**Project**

| project_id | employee_id |
|---|---|
| 1 | 1 |
| 1 | 2 |
| 1 | 3 |
| 2 | 1 |
| 2 | 4 |
| 3 | 5 |

**Employee**

| employee_id | name | experience_years |
|---|---|---|
| 1 | Khaled | 3 |
| 2 | Ali | 2 |
| 3 | John | 1 |
| 4 | Doe | 2 |

**Output**

| project_id | average_years |
|---|---|
| 1 | 2.0 |
| 2 | 2.5 |

Project 1 averages (3 + 2 + 1) / 3 = 2.00 and project 2 averages (3 + 2) / 2 = 2.50. Project 3 has no known employees, so it's left out. MySQL displays these as `2.00` and `2.50`.

## Hints

> [!tip]- Hint 1
> Join the assignment table to `Employee` to get each person's experience.

> [!tip]- Hint 2
> Group by `project_id` and use `ROUND(AVG(...), 2)`.

## Approach

> [!note]- Approach
> Inner-join `Project` to `Employee` on `employee_id` (this drops project 3, whose only employee is missing), group by project and average `experience_years`, rounded to two decimals.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT p.project_id, ROUND(AVG(e.experience_years), 2) AS average_years
> FROM Project p
> JOIN Employee e ON e.employee_id = p.employee_id
> GROUP BY p.project_id;
> ```

---
[[dbms-095-find-team-size-for-each-employee|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-097-warehouse-stock-manager|Next →]]

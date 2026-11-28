---
course: DBMS
kind: practice
module: 10
module_name: "Subqueries"
order: 133
title: "Orphan Employees"
difficulty: Basic
tags: [dbms, dbms-module-10, sql-practice]
status: todo
---
# Orphan Employees

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Problem
> Find the employees whose salary is **strictly less than 30000** and whose **manager has left the company**. When a manager leaves, their row is deleted from `employees`, but the reports still point to the old `manager_id`.
> - Employees with no manager (`manager_id IS NULL`) don't count.
> - Order by `employee_id`.

## Tables

**employees**

| column | type | notes |
|---|---|---|
| employee_id | INT | primary key |
| name | VARCHAR(30) |  |
| manager_id | INT | NULL if no manager; may reference a deleted employee |
| salary | INT |  |

## Example

**Input**

**employees**

| employee_id | name | manager_id | salary |
|---|---|---|---|
| 3 | Mila | 9 | 60301 |
| 12 | Antonella | NULL | 31000 |
| 13 | Emery | NULL | 67084 |
| 1 | Kalel | 11 | 21241 |
| 9 | Mikaela | NULL | 50937 |
| 11 | Joziah | 6 | 28485 |

**Output**

| employee_id |
|---|
| 11 |

## Hints

> [!tip]- Hint 1
> A manager has left if their `manager_id` isn't in the list of current `employee_id`s.

> [!tip]- Hint 2
> `NOT IN` is safe here because `employee_id` is a primary key (never NULL). A NULL `manager_id` makes the condition UNKNOWN, which correctly excludes those rows.

## Approach

> [!note]- Approach
> Filter to salaries below 30000 (Kalel, Joziah), then keep those whose `manager_id` is not a current employee. Kalel's manager 11 still exists; Joziah's manager 6 is gone, so only 11 is returned.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT employee_id
> FROM employees
> WHERE salary < 30000
>   AND manager_id NOT IN (SELECT employee_id FROM employees)
> ORDER BY employee_id;
> ```

---
[[dbms-132-find-all-employees-reporting-to-the-head-of-the-company|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-134-numeric-and-null-functions|Next →]]

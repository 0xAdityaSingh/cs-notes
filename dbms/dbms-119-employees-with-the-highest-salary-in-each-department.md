---
course: DBMS
kind: practice
module: 10
module_name: "Subqueries"
order: 119
title: "Employees with the Highest Salary in Each Department"
difficulty: Core
tags: [dbms, dbms-module-10, sql-practice]
status: todo
---
# Employees with the Highest Salary in Each Department

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Problem
> Find the employees who have the **highest salary in each department**. If several employees tie for the top salary, return all of them.
> - Departments with no employees don't appear.
> - Columns: `department`, `employee`, `salary`, in any order.

## Tables

**department**

| column | type | notes |
|---|---|---|
| id | INT | primary key |
| name | VARCHAR(30) |  |

**employee**

| column | type | notes |
|---|---|---|
| id | INT | primary key |
| name | VARCHAR(30) |  |
| salary | INT |  |
| department_id | INT | references department.id |

## Example

**Input**

**department**

| id | name |
|---|---|
| 1 | IT |
| 2 | Sales |
| 3 | HR |

**employee**

| id | name | salary | department_id |
|---|---|---|---|
| 1 | Joe | 70000 | 1 |
| 2 | Jim | 90000 | 1 |
| 3 | Henry | 80000 | 2 |
| 4 | Sam | 60000 | 2 |
| 5 | Max | 90000 | 1 |

**Output**

| department | employee | salary |
|---|---|---|
| IT | Jim | 90000 |
| IT | Max | 90000 |
| Sales | Henry | 80000 |

## Hints

> [!tip]- Hint 1
> `MAX(salary)` per `department_id` gives each department's top salary.

> [!tip]- Hint 2
> Keep employees whose `(department_id, salary)` pair is in that set. Ties are kept automatically.

## Approach

> [!note]- Approach
> The subquery returns `(department_id, max_salary)` pairs. A row-value `IN` keeps every employee matching their department's maximum (both Jim and Max in IT), and a join to `department` supplies the department name. HR has no employees, so it never appears.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT d.name AS department, e.name AS employee, e.salary
> FROM employee e
> JOIN department d ON d.id = e.department_id
> WHERE (e.department_id, e.salary) IN (
>     SELECT department_id, MAX(salary)
>     FROM employee
>     GROUP BY department_id
> );
> ```

---
[[dbms-118-salespersons-without-red-orders|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-120-find-the-most-recent-order-for-each-product|Next →]]

---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 88
title: "Employees With or Without Salary Records"
difficulty: Basic
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Employees With or Without Salary Records

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> Return **every employee** with their `emp_id`, `name` and `salary`. If an employee has no salary record, show `NULL` for the salary. Salary records for employees who don't exist must not appear. Order by `emp_id`.

## Tables

`employees`

| column | type | notes |
|---|---|---|
| emp_id | INT | primary key |
| name | VARCHAR(50) | |

`salaries`

| column | type | notes |
|---|---|---|
| emp_id | INT | at most one row per employee; may reference a missing employee |
| salary | INT | |

## Example

`employees`

| emp_id | name |
|---|---|
| 1 | Asha |
| 2 | Ravi |
| 3 | Meera |

`salaries`

| emp_id | salary |
|---|---|
| 1 | 50000 |
| 3 | 45000 |
| 9 | 1000 |

**Output**

| emp_id | name | salary |
|---|---|---|
| 1 | Asha | 50000 |
| 2 | Ravi | NULL |
| 3 | Meera | 45000 |

## Hints

> [!tip]- Hint 1
> Every employee must appear, whether or not they have a salary row.

> [!tip]- Hint 2
> Which join keeps all rows of the table written first and fills the rest with NULL?

## Approach

> [!note]- Approach
> `employees LEFT JOIN salaries` keeps every employee. Ravi has no salary row, so `salary` is NULL. The salary row for employee 9 has no employee, so a LEFT JOIN from `employees` never includes it.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT e.emp_id, e.name, s.salary
> FROM employees e
> LEFT JOIN salaries s ON s.emp_id = e.emp_id
> ORDER BY e.emp_id;
> ```

---
[[dbms-087-generate-all-possible-user-category-pairs|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-089-match-employees-with-their-salaries|Next →]]

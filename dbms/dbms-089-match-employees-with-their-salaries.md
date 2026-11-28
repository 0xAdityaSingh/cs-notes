---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 89
title: "Match Employees With Their Salaries"
difficulty: Basic
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Match Employees With Their Salaries

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> HR keeps names in `employees` and payroll keeps amounts in `salaries`, and the two systems have drifted apart: some employees have no salary, and some salaries belong to ids missing from `employees`.
>
> Return **every `emp_id` found in either table**, with `name` and `salary` (NULL where that side is missing), ordered by `emp_id`.

## Tables

`employees`

| column | type | notes |
|---|---|---|
| emp_id | INT | primary key |
| name | VARCHAR(50) | |

`salaries`

| column | type | notes |
|---|---|---|
| emp_id | INT | primary key |
| salary | INT | |

## Example

`employees`

| emp_id | name |
|---|---|
| 1 | Asha |
| 2 | Ravi |
| 4 | John |

`salaries`

| emp_id | salary |
|---|---|
| 1 | 50000 |
| 3 | 42000 |
| 4 | 61000 |

**Output**

| emp_id | name | salary |
|---|---|---|
| 1 | Asha | 50000 |
| 2 | Ravi | NULL |
| 3 | NULL | 42000 |
| 4 | John | 61000 |

## Hints

> [!tip]- Hint 1
> You need unmatched rows from **both** sides: that's a FULL OUTER JOIN, which MySQL doesn't have.

> [!tip]- Hint 2
> Take a LEFT JOIN from `employees`, then add the salary rows it missed. Make sure `emp_id` comes from whichever side exists.

## Approach

> [!note]- Approach
> Emulate a full outer join. The first branch, `employees LEFT JOIN salaries`, gives all employees (Ravi gets NULL salary). The second branch, `salaries LEFT JOIN employees ... WHERE e.emp_id IS NULL`, gives only the salary rows with no employee (id 3), taking `emp_id` from `salaries`. Combine with `UNION ALL` (the branches can't overlap) and sort by `emp_id`.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT e.emp_id AS emp_id, e.name, s.salary
> FROM employees e
> LEFT JOIN salaries s ON s.emp_id = e.emp_id
> UNION ALL
> SELECT s.emp_id, e.name, s.salary
> FROM salaries s
> LEFT JOIN employees e ON e.emp_id = s.emp_id
> WHERE e.emp_id IS NULL
> ORDER BY emp_id;
> ```

---
[[dbms-088-employees-with-or-without-salary-records|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-090-employees-earning-more-than-their-manager|Next →]]

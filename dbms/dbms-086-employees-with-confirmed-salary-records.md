---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 86
title: "Employees With Confirmed Salary Records"
difficulty: Basic
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Employees With Confirmed Salary Records

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> Salary records can be `'confirmed'` or `'pending'`, and an employee may have several of each.
>
> Return the `emp_id` and `name` of every employee who has **at least one confirmed** salary record. Each employee should appear **once**. Ignore salary records for employees who don't exist.

## Tables

`employees`

| column | type | notes |
|---|---|---|
| emp_id | INT | primary key |
| name | VARCHAR(50) | |

`salaries`

| column | type | notes |
|---|---|---|
| emp_id | INT | may reference a missing employee |
| amount | INT | |
| status | VARCHAR(10) | `'confirmed'` or `'pending'` |

## Example

`employees`

| emp_id | name |
|---|---|
| 1 | Asha |
| 2 | Ravi |
| 3 | Meera |
| 4 | John |

`salaries`

| emp_id | amount | status |
|---|---|---|
| 1 | 50000 | confirmed |
| 1 | 52000 | confirmed |
| 2 | 40000 | pending |
| 3 | 45000 | confirmed |
| 5 | 30000 | confirmed |

**Output**

| emp_id | name |
|---|---|
| 1 | Asha |
| 3 | Meera |

Asha has two confirmed records but appears once. Ravi only has a pending record. Employee 5 doesn't exist.

## Hints

> [!tip]- Hint 1
> Match employees to their salary rows, keeping only confirmed ones.

> [!tip]- Hint 2
> An employee with two confirmed rows would appear twice. How do you remove that duplicate?

## Approach

> [!note]- Approach
> `INNER JOIN` employees to salaries and filter `status = 'confirmed'`. This drops employees without confirmed records and the orphan salary row for employee 5. Because Asha matches two rows, add `DISTINCT` (or use `WHERE EXISTS (...)`, which never duplicates).

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT DISTINCT e.emp_id, e.name
> FROM employees e
> JOIN salaries s ON s.emp_id = e.emp_id
> WHERE s.status = 'confirmed';
> ```

---
[[dbms-085-customer-orders-overview|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-087-generate-all-possible-user-category-pairs|Next →]]

---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 84
title: "Employees and Their Departments"
difficulty: Basic
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Employees and Their Departments

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> Return the **name** of each employee together with the **name of their department**. Only include employees whose department exists in the `departments` table. Order by `emp_id`.

## Tables

`employees`

| column | type | notes |
|---|---|---|
| emp_id | INT | primary key |
| name | VARCHAR(50) | |
| dept_id | INT | may be NULL or point to a missing department |

`departments`

| column | type | notes |
|---|---|---|
| dept_id | INT | primary key |
| dept_name | VARCHAR(50) | |

## Example

`employees`

| emp_id | name | dept_id |
|---|---|---|
| 1 | Asha | 10 |
| 2 | Ravi | 20 |
| 3 | Meera | NULL |
| 4 | John | 30 |

`departments`

| dept_id | dept_name |
|---|---|
| 10 | Engineering |
| 20 | Sales |
| 40 | HR |

**Output**

| name | dept_name |
|---|---|
| Asha | Engineering |
| Ravi | Sales |

## Hints

> [!tip]- Hint 1
> You only want employees that have a matching department row.

> [!tip]- Hint 2
> Which join drops rows from both sides that have no partner?

## Approach

> [!note]- Approach
> An `INNER JOIN` on `dept_id` keeps only employee rows with a matching department. Meera (NULL `dept_id`) and John (department 30 doesn't exist) have no partner, so they're dropped, and so is HR, which has no employees.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT e.name, d.dept_name
> FROM employees e
> INNER JOIN departments d ON e.dept_id = d.dept_id
> ORDER BY e.emp_id;
> ```

---
[[dbms-083-natural-join|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-085-customer-orders-overview|Next →]]

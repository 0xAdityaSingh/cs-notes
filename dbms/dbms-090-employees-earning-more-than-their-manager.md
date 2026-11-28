---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 90
title: "Employees Earning More Than Their Manager"
difficulty: Basic
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Employees Earning More Than Their Manager

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> Each row of `employee` stores the employee's salary and the id of their manager (`NULL` for top-level managers). Managers are employees too.
>
> Return the `name` of every employee who earns **strictly more** than their manager.

## Tables

`employee`

| column | type | notes |
|---|---|---|
| id | INT | primary key |
| name | VARCHAR(50) | |
| salary | INT | |
| manager_id | INT | references `employee.id`; NULL if no manager |

## Example

`employee`

| id | name | salary | manager_id |
|---|---|---|---|
| 1 | Joe | 70000 | 3 |
| 2 | Henry | 80000 | 4 |
| 3 | Sam | 60000 | NULL |
| 4 | Max | 90000 | NULL |
| 5 | Lia | 60000 | 3 |

**Output**

| name |
|---|
| Joe |

Joe (70000) earns more than Sam (60000). Henry (80000) earns less than Max (90000). Lia (60000) earns the same as Sam, which is not *more*.

## Hints

> [!tip]- Hint 1
> The employee and the manager live in the same table. Use it twice with two aliases.

> [!tip]- Hint 2
> Join each employee row to its manager's row, then compare the two salaries.

## Approach

> [!note]- Approach
> Self join: alias the table as `e` (employee) and `m` (manager), matching `e.manager_id = m.id`. An inner join drops people with no manager, which is fine since they can't out-earn a manager. Keep rows where `e.salary > m.salary`; equal salaries don't qualify.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT e.name
> FROM employee e
> JOIN employee m ON e.manager_id = m.id
> WHERE e.salary > m.salary;
> ```

---
[[dbms-089-match-employees-with-their-salaries|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-091-students-enrolled-in-courses|Next →]]

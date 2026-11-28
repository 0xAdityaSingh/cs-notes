---
course: DBMS
kind: practice
module: 10
module_name: "Subqueries"
order: 122
title: "Incomplete Employee Records"
difficulty: Basic
tags: [dbms, dbms-module-10, sql-practice]
status: todo
---
# Incomplete Employee Records

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Problem
> Some employee information was lost: an employee may be missing their **name** (no row in `employees`) or their **salary** (no row in `salaries`). Report the IDs of all employees with **missing information**, ordered by `employee_id`.

## Tables

**employees**

| column | type | notes |
|---|---|---|
| employee_id | INT | primary key |
| name | VARCHAR(30) |  |

**salaries**

| column | type | notes |
|---|---|---|
| employee_id | INT | primary key |
| salary | INT |  |

## Example

**Input**

**employees**

| employee_id | name |
|---|---|
| 2 | Crew |
| 4 | Haven |
| 5 | Kristian |

**salaries**

| employee_id | salary |
|---|---|
| 5 | 76071 |
| 1 | 22517 |
| 4 | 63539 |

**Output**

| employee_id |
|---|
| 1 |
| 2 |

## Hints

> [!tip]- Hint 1
> An ID is incomplete if it's in one table but not the other.

> [!tip]- Hint 2
> MySQL has no `FULL OUTER JOIN`, so combine two `NOT IN` queries with `UNION`.

## Approach

> [!note]- Approach
> The first query finds employees with a name but no salary (2). The second finds salaries with no name (1). `UNION` merges and de-duplicates the two lists, and the final `ORDER BY` sorts the combined result.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT employee_id FROM employees
> WHERE employee_id NOT IN (SELECT employee_id FROM salaries)
> UNION
> SELECT employee_id FROM salaries
> WHERE employee_id NOT IN (SELECT employee_id FROM employees)
> ORDER BY employee_id;
> ```

---
[[dbms-121-find-transactions-with-maximum-amount-per-day|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-123-find-quiet-students-in-all-exams|Next →]]

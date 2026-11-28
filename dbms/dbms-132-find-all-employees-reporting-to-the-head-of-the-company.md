---
course: DBMS
kind: practice
module: 10
module_name: "Subqueries"
order: 132
title: "Find All Employees Reporting to the Head of the Company"
difficulty: Core
tags: [dbms, dbms-module-10, sql-practice]
status: todo
---
# Find All Employees Reporting to the Head of the Company

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Problem
> The head of the company is the employee with `employee_id = 1`, whose `manager_id` is also 1. Report the IDs of all employees who report to the head **directly or indirectly**, through any number of levels.
> - Don't include the head.
> - Return the result in any order.

## Tables

**employees**

| column | type | notes |
|---|---|---|
| employee_id | INT | primary key |
| employee_name | VARCHAR(30) |  |
| manager_id | INT | the head's manager_id is their own id |

## Example

**Input**

**employees**

| employee_id | employee_name | manager_id |
|---|---|---|
| 1 | Boss | 1 |
| 3 | Alice | 3 |
| 2 | Bob | 1 |
| 4 | Daniel | 2 |
| 7 | Luis | 4 |
| 8 | Jhon | 3 |
| 9 | Angela | 8 |
| 77 | Robert | 1 |

**Output**

| employee_id |
|---|
| 2 |
| 77 |
| 4 |
| 7 |

## Hints

> [!tip]- Hint 1
> Start with the head's direct reports (`manager_id = 1`, excluding employee 1 themselves).

> [!tip]- Hint 2
> Use `WITH RECURSIVE` to repeatedly add employees whose manager is already in the set. Excluding self-managed rows stops the recursion from looping.

## Approach

> [!note]- Approach
> The anchor member selects the head's direct reports (Bob, Robert). The recursive member joins `employees` to the rows found so far, pulling in Daniel and then Luis. Alice manages herself and isn't connected to the head, so neither she nor her reports appear. The `employee_id <> manager_id` guard keeps self-references from looping forever.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> WITH RECURSIVE chain AS (
>     SELECT employee_id
>     FROM employees
>     WHERE manager_id = 1 AND employee_id <> 1
>     UNION ALL
>     SELECT e.employee_id
>     FROM employees e
>     JOIN chain c ON e.manager_id = c.employee_id
>     WHERE e.employee_id <> e.manager_id
> )
> SELECT employee_id FROM chain;
> ```

---
[[dbms-131-immediate-first-orders-percentage|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-133-orphan-employees|Next →]]

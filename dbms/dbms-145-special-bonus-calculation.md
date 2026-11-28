---
course: DBMS
kind: practice
module: 11
module_name: "Functions (Math and Conditional)"
order: 145
title: "Special Bonus Calculation"
difficulty: Basic
tags: [dbms, dbms-module-11, sql-practice]
status: todo
---
# Special Bonus Calculation

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Problem
> Calculate each employee's **bonus**: the bonus equals 100% of their salary if the employee's id is **odd** and their name **doesn't start with 'M'**. Otherwise the bonus is 0.
> - Return `employee_id` and `bonus`, ordered by `employee_id`.

## Tables

**employees**

| column | type | notes |
|---|---|---|
| employee_id | INT | primary key |
| name | VARCHAR | |
| salary | INT | |

## Example

**employees**

| employee_id | name | salary |
|---|---|---|
| 2 | Meir | 3000 |
| 3 | Michael | 3800 |
| 7 | Addilyn | 7400 |
| 8 | Juan | 6100 |
| 9 | Kannon | 7700 |

**Output**

| employee_id | bonus |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 7 | 7400 |
| 8 | 0 |
| 9 | 7700 |

Employee 3 has an odd id but his name starts with 'M'; employees 2 and 8 have even ids.

## Hints

> [!tip]- Hint 1
> Odd ids: `employee_id % 2 = 1`. Names starting with M: `name LIKE 'M%'`.

> [!tip]- Hint 2
> Combine both conditions in one CASE branch that returns `salary`, with `ELSE 0`.

## Approach

> [!note]- Approach
> A searched CASE checks both rules together: `employee_id % 2 = 1 AND name NOT LIKE 'M%'` returns the salary, everything else returns 0. Sort by `employee_id`.
>
> **Time:** O(n log n) for the sort.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT employee_id,
>        CASE WHEN employee_id % 2 = 1 AND name NOT LIKE 'M%' THEN salary
>             ELSE 0 END AS bonus
> FROM employees
> ORDER BY employee_id;
> ```

---
[[dbms-144-instant-food-delivery|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-146-node-classification|Next →]]

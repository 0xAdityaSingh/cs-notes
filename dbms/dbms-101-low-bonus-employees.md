---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 101
title: "Low Bonus Employees"
difficulty: Basic
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Low Bonus Employees

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> Report the `name` and `bonus` of every employee whose bonus is **less than 1000**, including employees who have **no bonus record** (show `NULL`).

## Tables

**Employee**

| column | type | notes |
|---|---|---|
| empId | INT | primary key |
| name | VARCHAR(30) |  |
| supervisor | INT | nullable |
| salary | INT |  |

**Bonus**

| column | type | notes |
|---|---|---|
| empId | INT | primary key, references Employee |
| bonus | INT |  |

## Example

**Employee**

| empId | name | supervisor | salary |
|---|---|---|---|
| 3 | Brad | NULL | 4000 |
| 1 | John | 3 | 1000 |
| 2 | Dan | 3 | 2000 |
| 4 | Thomas | 3 | 4000 |

**Bonus**

| empId | bonus |
|---|---|
| 2 | 500 |
| 4 | 2000 |
| 3 | 1000 |

**Output**

| name | bonus |
|---|---|
| John | NULL |
| Dan | 500 |

Brad's bonus is exactly 1000, which isn't less than 1000, so he's excluded.

## Hints

> [!tip]- Hint 1
> Employees without a bonus row must still appear, so keep all of `Employee` with a `LEFT JOIN`.

> [!tip]- Hint 2
> `b.bonus < 1000` is unknown (not true) when `bonus` is `NULL`, so add `OR b.bonus IS NULL`.

## Approach

> [!note]- Approach
> `Employee LEFT JOIN Bonus` keeps every employee. Filter with `WHERE b.bonus < 1000 OR b.bonus IS NULL`. Putting the condition in `WHERE` (not `ON`) is deliberate: you want to remove rows, not just unmatch them.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT e.name, b.bonus
> FROM Employee e
> LEFT JOIN Bonus b ON b.empId = e.empId
> WHERE b.bonus < 1000
>    OR b.bonus IS NULL;
> ```

---
[[dbms-100-students-enrolled-in-non-existent-departments|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-102-available-seat-streaks|Next →]]

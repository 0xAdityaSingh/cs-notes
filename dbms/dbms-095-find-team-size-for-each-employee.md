---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 95
title: "Find Team Size for Each Employee"
difficulty: Basic
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Find Team Size for Each Employee

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> Each employee belongs to a team. Return every `employee_id` together with the **size of their team**.

## Tables

**Employee**

| column | type | notes |
|---|---|---|
| employee_id | INT | primary key |
| team_id | INT |  |

## Example

**Employee**

| employee_id | team_id |
|---|---|
| 1 | 8 |
| 2 | 8 |
| 3 | 8 |
| 4 | 7 |
| 5 | 9 |
| 6 | 9 |

**Output**

| employee_id | team_size |
|---|---|
| 1 | 3 |
| 2 | 3 |
| 3 | 3 |
| 4 | 1 |
| 5 | 2 |
| 6 | 2 |

## Hints

> [!tip]- Hint 1
> `GROUP BY team_id` gives sizes per team, but you lose the individual employees.

> [!tip]- Hint 2
> Compute team sizes in a **derived table** and join it back to `Employee` on `team_id`.

## Approach

> [!note]- Approach
> A subquery `SELECT team_id, COUNT(*) AS team_size FROM Employee GROUP BY team_id` produces one row per team. Joining it back to `Employee` attaches the size to every member. A window function `COUNT(*) OVER (PARTITION BY team_id)` does the same in one pass.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT e.employee_id, t.team_size
> FROM Employee e
> JOIN (
>     SELECT team_id, COUNT(*) AS team_size
>     FROM Employee
>     GROUP BY team_id
> ) t ON t.team_id = e.team_id;
> ```

---
[[dbms-094-suspended-accounts|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-096-average-experience-by-project|Next →]]

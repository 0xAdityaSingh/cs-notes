---
course: DBMS
kind: practice
module: 10
module_name: "Subqueries"
order: 114
title: "High-Report Managers"
difficulty: Core
tags: [dbms, dbms-module-10, sql-practice]
status: todo
---
# High-Report Managers

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Problem
> Find the names of managers who have **at least five direct reports**.
> - A manager must exist as a row in `employee` to be reported.
> - Return the result in any order.

## Tables

**employee**

| column | type | notes |
|---|---|---|
| id | INT | primary key |
| name | VARCHAR(30) |  |
| department | VARCHAR(10) |  |
| manager_id | INT | NULL for the top-level employee; may point to an id that no longer exists |

## Example

**Input**

**employee**

| id | name | department | manager_id |
|---|---|---|---|
| 101 | John | A | NULL |
| 102 | Dan | A | 101 |
| 103 | James | A | 101 |
| 104 | Amy | A | 101 |
| 105 | Anne | A | 101 |
| 106 | Ron | B | 101 |
| 107 | Lia | B | 102 |
| 108 | Sam | B | 102 |
| 109 | Kai | C | 999 |
| 110 | Noor | C | 999 |
| 111 | Ivo | C | 999 |
| 112 | Uma | C | 999 |
| 113 | Pia | C | 999 |

**Output**

| name |
|---|
| John |

## Hints

> [!tip]- Hint 1
> Group employees by `manager_id` and keep the groups with `COUNT(*) >= 5`.

> [!tip]- Hint 2
> Use that list of manager ids in an `IN` subquery against `employee.id`: ids that don't exist (like 999) simply won't match.

## Approach

> [!note]- Approach
> The subquery `SELECT manager_id FROM employee GROUP BY manager_id HAVING COUNT(*) >= 5` returns 101 and 999. Filtering `employee` with `id IN (...)` keeps only managers that are actual employees, so the departed manager 999 drops out.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT name
> FROM employee
> WHERE id IN (
>     SELECT manager_id
>     FROM employee
>     GROUP BY manager_id
>     HAVING COUNT(*) >= 5
> );
> ```

---
[[dbms-113-contest-participation-rate|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-115-all-product-buyers|Next →]]

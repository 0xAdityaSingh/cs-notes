---
course: DBMS
kind: practice
module: 10
module_name: "Subqueries"
order: 113
title: "Contest Participation Rate"
difficulty: Basic
tags: [dbms, dbms-module-10, sql-practice]
status: todo
---
# Contest Participation Rate

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Problem
> Each user can register for any number of contests. For every contest, find the **percentage of all users** who registered, rounded to **2 decimal places**.
> - Order by `percentage` descending, then `contest_id` ascending.

## Tables

**users**

| column | type | notes |
|---|---|---|
| user_id | INT | primary key |
| user_name | VARCHAR(30) |  |

**register**

| column | type | notes |
|---|---|---|
| contest_id | INT | part of the key |
| user_id | INT | part of the key |

## Example

**Input**

**users**

| user_id | user_name |
|---|---|
| 6 | Alice |
| 2 | Bob |
| 7 | Alex |

**register**

| contest_id | user_id |
|---|---|
| 215 | 6 |
| 209 | 2 |
| 208 | 2 |
| 210 | 6 |
| 208 | 6 |
| 209 | 7 |
| 209 | 6 |
| 215 | 7 |
| 208 | 7 |
| 210 | 2 |
| 207 | 2 |
| 210 | 7 |

**Output**

| contest_id | percentage |
|---|---|
| 208 | 100.0 |
| 209 | 100.0 |
| 210 | 100.0 |
| 215 | 66.67 |
| 207 | 33.33 |

## Hints

> [!tip]- Hint 1
> The denominator is the same for every contest: the total number of users. A scalar subquery can compute it once.

> [!tip]- Hint 2
> Group `register` by `contest_id`, divide the count by `(SELECT COUNT(*) FROM users)`, multiply by 100 and round.

## Approach

> [!note]- Approach
> Count registrations per contest with `GROUP BY contest_id`. The scalar subquery `(SELECT COUNT(*) FROM users)` gives the total user count. Use `100.0` so the division isn't integer division, round to 2 places, and sort as required.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT contest_id,
>        ROUND(COUNT(user_id) * 100.0 / (SELECT COUNT(*) FROM users), 2) AS percentage
> FROM register
> GROUP BY contest_id
> ORDER BY percentage DESC, contest_id;
> ```

---
[[dbms-112-correlated-subqueries|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-114-high-report-managers|Next →]]

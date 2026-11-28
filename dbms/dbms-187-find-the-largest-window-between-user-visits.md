---
course: DBMS
kind: practice
module: 14
module_name: "Window Functions"
order: 187
title: "Find the Largest Window Between User Visits"
difficulty: Core
tags: [dbms, dbms-module-14, sql-practice]
status: todo
---
# Find the Largest Window Between User Visits

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 14: Window Functions</span>

> [!abstract] Problem
> For each user in `visits`, find the **largest number of days between two consecutive visits**. Treat **2024-12-31** as a final "visit" for everyone, so the gap after the last real visit counts too. Return `user_id` and `biggest_window`, ordered by `user_id`.

## Tables

**visits**

| column | type | notes |
|---|---|---|
| user_id | INT | |
| visit_date | DATE | a user may visit several times a day |

## Example

**Input:** visits

| user_id | visit_date |
|---|---|
| 1 | 2024-11-28 |
| 1 | 2024-10-20 |
| 1 | 2024-12-03 |
| 2 | 2024-10-05 |
| 2 | 2024-12-09 |
| 3 | 2024-11-11 |

**Output:**

| user_id | biggest_window |
|---|---|
| 1 | 39 |
| 2 | 65 |
| 3 | 50 |

User 1: gaps 39 (Oct 20 → Nov 28), 5, then 28 to Dec 31 → 39.

## Hints

> [!tip]- Hint 1
> `LEAD(visit_date, 1, '2024-12-31')` per user gives the next visit, defaulting to the cut-off date.

> [!tip]- Hint 2
> Take the day difference for each row, then `MAX` per user.

## Approach

> [!note]- Approach
> 1. For every visit, `LEAD` the next visit date for the same user, using 2024-12-31 as the default.
> 2. Compute the difference in days.
> 3. Group by user and take the maximum.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT user_id, MAX(gap) AS biggest_window
> FROM (
>     SELECT user_id,
>            DATEDIFF(LEAD(visit_date, 1, '2024-12-31') OVER (PARTITION BY user_id ORDER BY visit_date),
>                     visit_date) AS gap
>     FROM visits
> ) g
> GROUP BY user_id
> ORDER BY user_id;
> ```

---
[[dbms-186-track-continuous-periods-of-task-failures-and-successes|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-188-top-3-salaries-per-department|Next →]]

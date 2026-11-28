---
course: DBMS
kind: practice
module: 13
module_name: "Dates and Time"
order: 171
title: "Latest 2020 Login"
difficulty: Basic
tags: [dbms, dbms-module-13, sql-practice]
status: todo
---
# Latest 2020 Login

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 13: Dates and Time</span>

> [!abstract] Problem
> Report the **latest login in 2020** for every user who logged in at least once during 2020. Users with no 2020 logins are excluded.
>
> Return `user_id` and `last_stamp`, in any order.

## Tables

**Logins**

| column | type | notes |
|---|---|---|
| user_id | INT | |
| time_stamp | DATETIME | (user_id, time_stamp) is the primary key |

## Example

**Logins**

| user_id | time_stamp |
|---|---|
| 6 | 2020-06-30 15:06:07 |
| 6 | 2021-04-21 14:06:06 |
| 6 | 2019-03-07 00:18:15 |
| 8 | 2020-02-01 05:10:53 |
| 8 | 2020-12-30 00:46:50 |
| 2 | 2020-01-16 02:49:50 |
| 2 | 2019-08-25 07:59:08 |
| 14 | 2019-07-14 09:00:00 |
| 14 | 2021-01-06 11:59:59 |

**Output**

| user_id | last_stamp |
|---|---|
| 6 | 2020-06-30 15:06:07 |
| 8 | 2020-12-30 00:46:50 |
| 2 | 2020-01-16 02:49:50 |

User 14 never logged in during 2020, so they're excluded.

## Hints

> [!tip]- Hint 1
> Filter to 2020 first, then take the maximum per user.

> [!tip]- Hint 2
> Use a half-open range (`>= '2020-01-01' AND < '2021-01-01'`) so logins late on 31 December are kept and an index can be used.

## Approach

> [!note]- Approach
> Keep only rows in 2020 with a range filter, `GROUP BY user_id`, and select `MAX(time_stamp)`. Users without 2020 rows simply produce no group.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT user_id, MAX(time_stamp) AS last_stamp
> FROM Logins
> WHERE time_stamp >= '2020-01-01'
>   AND time_stamp <  '2021-01-01'
> GROUP BY user_id;
> ```

---
[[dbms-170-current-date-and-time|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-172-kid-friendly-movies-in-last-month|Next →]]

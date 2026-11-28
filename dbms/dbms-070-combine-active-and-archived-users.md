---
course: DBMS
kind: practice
module: 8
module_name: "Set Operations"
order: 70
title: "Combine Active and Archived Users"
difficulty: Basic
tags: [dbms, dbms-module-8, sql-practice]
status: todo
---
# Combine Active and Archived Users

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 8: Set Operations</span>

> [!abstract] Problem
> A company keeps current users in `active_users` and old accounts in `archived_users`. Some users were copied into the archive while still active, so they appear in both tables.
>
> Return **every user exactly once** with their `user_id` and `email`, ordered by `user_id`.

## Tables

`active_users`

| column | type | notes |
|---|---|---|
| user_id | INT | primary key |
| email | VARCHAR(100) | |

`archived_users`

| column | type | notes |
|---|---|---|
| user_id | INT | primary key |
| email | VARCHAR(100) | may be NULL |

## Example

`active_users`

| user_id | email |
|---|---|
| 1 | a@x.com |
| 2 | b@x.com |
| 3 | c@x.com |

`archived_users`

| user_id | email |
|---|---|
| 3 | c@x.com |
| 4 | d@x.com |
| 5 | NULL |

**Output**

| user_id | email |
|---|---|
| 1 | a@x.com |
| 2 | b@x.com |
| 3 | c@x.com |
| 4 | d@x.com |
| 5 | NULL |

User 3 is in both tables but appears once. User 5 has no email but is still a user.

## Hints

> [!tip]- Hint 1
> You need rows from two tables with the same shape, stacked on top of each other.

> [!tip]- Hint 2
> Which set operator removes the duplicate row for user 3?

## Approach

> [!note]- Approach
> Both tables have the same columns, so stack them with a set operator. `UNION` removes the duplicate `(3, 'c@x.com')` row, while `UNION ALL` would keep it twice. `ORDER BY` at the end sorts the combined result.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT user_id, email FROM active_users
> UNION
> SELECT user_id, email FROM archived_users
> ORDER BY user_id;
> ```

---
[[dbms-069-intersection|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-071-merge-recent-orders-from-multiple-sources|Next →]]

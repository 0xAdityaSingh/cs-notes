---
course: DBMS
kind: practice
module: 7
module_name: "Aggregation and Analysis"
order: 59
title: "User Follower Count"
difficulty: Basic
tags: [dbms, dbms-module-7, sql-practice]
status: todo
---
# User Follower Count

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 7: Aggregation and Analysis</span>

> [!abstract] Problem
> Each row says `follower_id` follows `user_id` (each pair appears once). Return each user's number of followers as `followers_count`, **ordered by `user_id` ascending**.

## Tables

**Followers**

| column | type | notes |
|---|---|---|
| user_id | INT | |
| follower_id | INT | (user_id, follower_id) is the primary key |

## Example

**Input**

**Followers**

| user_id | follower_id |
|---|---|
| 0 | 1 |
| 1 | 0 |
| 2 | 0 |
| 2 | 1 |

**Output**

| user_id | followers_count |
|---|---|
| 0 | 1 |
| 1 | 1 |
| 2 | 2 |

## Hints

> [!tip]- Hint 1
> One output row per user being followed.

> [!tip]- Hint 2
> The pairs are unique, so counting rows per user is enough.

## Approach

> [!note]- Approach
> `GROUP BY user_id`, `COUNT(follower_id)`, then `ORDER BY user_id`.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT user_id, COUNT(follower_id) AS followers_count
> FROM Followers
> GROUP BY user_id
> ORDER BY user_id;
> ```

---
[[dbms-058-unique-subjects-per-teacher|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-060-crm-automotive-sales-analysis|Next →]]

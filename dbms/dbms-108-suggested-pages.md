---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 108
title: "Suggested Pages"
difficulty: Core
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Suggested Pages

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> Recommend pages to the user with `user_id = 1`: pages **liked by their friends** that user 1 **hasn't liked** already. Return each recommended page once.
> - Friendship is mutual, but each pair is stored once, in either column order.

## Tables

**Friendship**

| column | type | notes |
|---|---|---|
| user1_id | INT |  |
| user2_id | INT | (user1_id, user2_id) is the primary key |

**Likes**

| column | type | notes |
|---|---|---|
| user_id | INT |  |
| page_id | INT | (user_id, page_id) is the primary key |

## Example

**Friendship**

| user1_id | user2_id |
|---|---|
| 1 | 2 |
| 1 | 3 |
| 1 | 4 |
| 2 | 3 |
| 2 | 4 |
| 2 | 5 |
| 6 | 1 |

**Likes**

| user_id | page_id |
|---|---|
| 1 | 88 |
| 2 | 23 |
| 3 | 24 |
| 4 | 56 |
| 5 | 11 |
| 6 | 33 |
| 2 | 77 |
| 3 | 77 |
| 6 | 88 |

**Output**

| recommended_page |
|---|
| 23 |
| 24 |
| 56 |
| 33 |
| 77 |

User 5 likes page 11 but isn't a friend of user 1. User 6 likes page 88, which user 1 already likes.

## Hints

> [!tip]- Hint 1
> First collect user 1's friends. Because a pair can be stored as `(1, x)` or `(x, 1)`, you need both directions: a `UNION` of two queries.

> [!tip]- Hint 2
> Join the friend list to `Likes`, then exclude pages user 1 already likes and remove duplicates.

## Approach

> [!note]- Approach
> 1. Friends of 1 = `user2_id` where `user1_id = 1`, `UNION` `user1_id` where `user2_id = 1` (gives 2, 3, 4, 6). User 6 only appears in the second form.
> 2. Join that set to `Likes` to get their pages.
> 3. Remove pages user 1 already likes (88) with `NOT IN`; it's safe here because `page_id` is part of the primary key and can't be `NULL`.
> 4. `DISTINCT`, since page 77 is liked by two friends.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT DISTINCT l.page_id AS recommended_page
> FROM Likes l
> JOIN (
>     SELECT user2_id AS friend_id FROM Friendship WHERE user1_id = 1
>     UNION
>     SELECT user1_id FROM Friendship WHERE user2_id = 1
> ) f ON f.friend_id = l.user_id
> WHERE l.page_id NOT IN (SELECT page_id FROM Likes WHERE user_id = 1);
> ```

---
[[dbms-107-most-frequent-travellers|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-109-everything-about-subqueries|Next →]]

---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 87
title: "Generate All Possible User-Category Pairs"
difficulty: Basic
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Generate All Possible User-Category Pairs

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> A recommendation job needs **every possible (user, category) pair**. Return `user_id`, `name`, `category_id` and `category`, ordered by `user_id`, then `category_id`.

## Tables

`users`

| column | type | notes |
|---|---|---|
| user_id | INT | primary key |
| name | VARCHAR(50) | |

`categories`

| column | type | notes |
|---|---|---|
| category_id | INT | primary key |
| category | VARCHAR(50) | |

## Example

`users`

| user_id | name |
|---|---|
| 1 | Asha |
| 2 | Ravi |

`categories`

| category_id | category |
|---|---|
| 1 | Books |
| 2 | Music |
| 3 | Sports |

**Output**

| user_id | name | category_id | category |
|---|---|---|---|
| 1 | Asha | 1 | Books |
| 1 | Asha | 2 | Music |
| 1 | Asha | 3 | Sports |
| 2 | Ravi | 1 | Books |
| 2 | Ravi | 2 | Music |
| 2 | Ravi | 3 | Sports |

## Hints

> [!tip]- Hint 1
> There's no relationship between the tables: you want every combination.

> [!tip]- Hint 2
> With 2 users and 3 categories you should get 2 × 3 = 6 rows.

## Approach

> [!note]- Approach
> A `CROSS JOIN` returns the Cartesian product, pairing every user with every category, with no join condition needed. Sort by user, then category, for a stable output.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT u.user_id, u.name, c.category_id, c.category
> FROM users u
> CROSS JOIN categories c
> ORDER BY u.user_id, c.category_id;
> ```

---
[[dbms-086-employees-with-confirmed-salary-records|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-088-employees-with-or-without-salary-records|Next →]]

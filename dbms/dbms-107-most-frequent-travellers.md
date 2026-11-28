---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 107
title: "Most Frequent Travellers"
difficulty: Basic
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Most Frequent Travellers

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> Report the distance travelled by **each user** (users with no rides travelled 0). Order the result by `travelled_distance` descending, then by `name` ascending.

## Tables

**Users**

| column | type | notes |
|---|---|---|
| id | INT | primary key |
| name | VARCHAR(30) |  |

**Rides**

| column | type | notes |
|---|---|---|
| id | INT | primary key |
| user_id | INT | references Users |
| distance | INT |  |

## Example

**Users**

| id | name |
|---|---|
| 1 | Alice |
| 2 | Bob |
| 3 | Alex |
| 4 | Donald |
| 7 | Lee |
| 13 | Jonathan |
| 19 | Elvis |

**Rides**

| id | user_id | distance |
|---|---|---|
| 1 | 1 | 120 |
| 2 | 2 | 317 |
| 3 | 3 | 222 |
| 4 | 7 | 100 |
| 5 | 13 | 312 |
| 6 | 19 | 50 |
| 7 | 7 | 120 |
| 8 | 19 | 400 |
| 9 | 7 | 230 |

**Output**

| name | travelled_distance |
|---|---|
| Elvis | 450 |
| Lee | 450 |
| Bob | 317 |
| Jonathan | 312 |
| Alex | 222 |
| Alice | 120 |
| Donald | 0 |

## Hints

> [!tip]- Hint 1
> Donald has no rides but must appear, so keep all users with a `LEFT JOIN`.

> [!tip]- Hint 2
> `SUM` over no rows gives `NULL`; convert it to 0 with `IFNULL` (or `COALESCE`). Group by `id`, not just `name`, in case two users share a name.

## Approach

> [!note]- Approach
> `Users LEFT JOIN Rides`, group by user id and name, `IFNULL(SUM(distance), 0)`. Sort by the total descending and break ties (Elvis and Lee both 450) by name.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT u.name, IFNULL(SUM(r.distance), 0) AS travelled_distance
> FROM Users u
> LEFT JOIN Rides r ON r.user_id = u.id
> GROUP BY u.id, u.name
> ORDER BY travelled_distance DESC, u.name ASC;
> ```

---
[[dbms-106-updated-bank-balances|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-108-suggested-pages|Next →]]

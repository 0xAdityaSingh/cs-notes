---
course: DBMS
kind: practice
module: 10
module_name: "Subqueries"
order: 117
title: "Find the First Device Logged In by Each Player"
difficulty: Basic
tags: [dbms, dbms-module-10, sql-practice]
status: todo
---
# Find the First Device Logged In by Each Player

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Problem
> For each player, report the `device_id` they used on their **first login date**.

## Tables

**activity**

| column | type | notes |
|---|---|---|
| player_id | INT | part of the key |
| device_id | INT |  |
| event_date | DATE | part of the key |
| games_played | INT |  |

## Example

**Input**

**activity**

| player_id | device_id | event_date | games_played |
|---|---|---|---|
| 1 | 2 | 2016-03-01 | 5 |
| 1 | 2 | 2016-05-02 | 6 |
| 2 | 3 | 2017-06-25 | 1 |
| 3 | 1 | 2016-03-02 | 0 |
| 3 | 4 | 2018-07-03 | 5 |

**Output**

| player_id | device_id |
|---|---|
| 1 | 2 |
| 2 | 3 |
| 3 | 1 |

## Hints

> [!tip]- Hint 1
> `MIN(event_date)` per player gives each player's first login date.

> [!tip]- Hint 2
> Match rows on **both** columns: `(player_id, event_date) IN (SELECT player_id, MIN(event_date) ...)`.

## Approach

> [!note]- Approach
> The subquery returns one `(player_id, first_date)` pair per player. A row-value `IN` keeps exactly the activity rows matching those pairs, and their `device_id` is the answer. Since `(player_id, event_date)` is the primary key, each player gets exactly one row.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT player_id, device_id
> FROM activity
> WHERE (player_id, event_date) IN (
>     SELECT player_id, MIN(event_date)
>     FROM activity
>     GROUP BY player_id
> );
> ```

---
[[dbms-116-highest-non-repeating-number|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-118-salespersons-without-red-orders|Next →]]

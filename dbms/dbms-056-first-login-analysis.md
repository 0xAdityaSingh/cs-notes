---
course: DBMS
kind: practice
module: 7
module_name: "Aggregation and Analysis"
order: 56
title: "First Login Analysis"
difficulty: Basic
tags: [dbms, dbms-module-7, sql-practice]
status: todo
---
# First Login Analysis

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 7: Aggregation and Analysis</span>

> [!abstract] Problem
> Each row records one day a player logged in and how many games they played. Return each player's **first login date** as `first_login`, in any order.

## Tables

**Activity**

| column | type | notes |
|---|---|---|
| player_id | INT | |
| device_id | INT | |
| event_date | DATE | |
| games_played | INT | may be 0 |

## Example

**Input**

**Activity**

| player_id | device_id | event_date | games_played |
|---|---|---|---|
| 1 | 2 | 2016-03-01 | 5 |
| 1 | 2 | 2016-05-02 | 6 |
| 2 | 3 | 2017-06-25 | 1 |
| 3 | 1 | 2016-03-02 | 0 |
| 3 | 4 | 2018-07-03 | 5 |
| 3 | 4 | 2016-03-02 | 2 |

**Output**

| player_id | first_login |
|---|---|
| 1 | 2016-03-01 |
| 2 | 2017-06-25 |
| 3 | 2016-03-02 |

Player 3 logged in twice on 2016-03-02 from different devices; it's still one first-login date.

## Hints

> [!tip]- Hint 1
> You need one output row per player.

> [!tip]- Hint 2
> The earliest date is the minimum date.

## Approach

> [!note]- Approach
> `GROUP BY player_id` and take `MIN(event_date)`. Dates compare chronologically, so MIN gives the first one; duplicates on that date don't matter.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT player_id, MIN(event_date) AS first_login
> FROM Activity
> GROUP BY player_id;
> ```

---
[[dbms-055-having-clause-basics-having-with-count|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-057-employee-work-time-summary|Next →]]

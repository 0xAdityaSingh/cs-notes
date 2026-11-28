---
course: DBMS
kind: practice
module: 14
module_name: "Window Functions"
order: 185
title: "Follow-up Game Activity"
difficulty: Core
tags: [dbms, dbms-module-14, sql-practice]
status: todo
---
# Follow-up Game Activity

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 14: Window Functions</span>

> [!abstract] Problem
> The `activity` table logs player logins. For each player, find their **first login date** and report the **fraction of players** who logged in again on the **day right after** their first login. Round to 2 decimal places.

## Tables

**activity**

| column | type | notes |
|---|---|---|
| player_id | INT | |
| event_date | DATE | (player_id, event_date) is unique |
| games_played | INT | |

## Example

**Input:** activity

| player_id | event_date | games_played |
|---|---|---|
| 1 | 2024-03-01 | 5 |
| 1 | 2024-03-02 | 6 |
| 2 | 2024-06-25 | 1 |
| 3 | 2024-03-02 | 0 |
| 3 | 2024-07-03 | 5 |
| 4 | 2024-01-10 | 2 |
| 4 | 2024-01-11 | 3 |

**Output:**

| fraction |
|---|
| 0.5 |

Players 1 and 4 came back the next day; 2 of 4 players → 0.5.

## Hints

> [!tip]- Hint 1
> First find each player's first login with `MIN(event_date)` or `ROW_NUMBER()`.

> [!tip]- Hint 2
> Use `LEAD(event_date)` per player ordered by date: on the first-login row, the next date tells you whether they returned the very next day.

## Approach

> [!note]- Approach
> 1. For each row compute `ROW_NUMBER()` and `LEAD(event_date)` per player ordered by date.
> 2. Keep the row with `rn = 1` (the first login).
> 3. It counts as a return if the next date is exactly one day later.
> 4. Average a 1/0 flag over all players and round.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> WITH ranked AS (
>     SELECT player_id, event_date,
>            ROW_NUMBER() OVER (PARTITION BY player_id ORDER BY event_date) AS rn,
>            LEAD(event_date) OVER (PARTITION BY player_id ORDER BY event_date) AS next_date
>     FROM activity
> )
> SELECT ROUND(AVG(CASE WHEN DATEDIFF(next_date, event_date) = 1 THEN 1 ELSE 0 END), 2) AS fraction
> FROM ranked
> WHERE rn = 1;
> ```

---
[[dbms-184-real-life-use-cases|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-186-track-continuous-periods-of-task-failures-and-successes|Next →]]

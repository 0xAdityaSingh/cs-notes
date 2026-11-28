---
course: DBMS
kind: practice
module: 10
module_name: "Subqueries"
order: 127
title: "Tennis Grand Slam Winners"
difficulty: Core
tags: [dbms, dbms-module-10, sql-practice]
status: todo
---
# Tennis Grand Slam Winners

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Problem
> Each row of `championships` stores the `player_id` of the winner of each of the four Grand Slam tournaments in a given year. Report how many Grand Slams each player has won.
> - Players who never won a Grand Slam are not reported.
> - Columns: `player_id`, `player_name`, `grand_slams_count`, in any order.

## Tables

**players**

| column | type | notes |
|---|---|---|
| player_id | INT | primary key |
| player_name | VARCHAR(30) |  |

**championships**

| column | type | notes |
|---|---|---|
| year | INT | primary key |
| Wimbledon | INT | player_id of the winner |
| Fr_open | INT | player_id of the winner |
| US_open | INT | player_id of the winner |
| Au_open | INT | player_id of the winner |

## Example

**Input**

**players**

| player_id | player_name |
|---|---|
| 1 | Nadal |
| 2 | Federer |
| 3 | Novak |

**championships**

| year | Wimbledon | Fr_open | US_open | Au_open |
|---|---|---|---|---|
| 2018 | 1 | 1 | 1 | 1 |
| 2019 | 1 | 1 | 2 | 2 |
| 2020 | 2 | 1 | 2 | 2 |

**Output**

| player_id | player_name | grand_slams_count |
|---|---|---|
| 1 | Nadal | 7 |
| 2 | Federer | 5 |

## Hints

> [!tip]- Hint 1
> The winners are spread across four columns. Unpivot them into one column with `UNION ALL`.

> [!tip]- Hint 2
> Use `UNION ALL`, not `UNION`: `UNION` would remove repeated wins by the same player.

## Approach

> [!note]- Approach
> A derived table stacks the four winner columns into a single `player_id` column, one row per title won. Joining it to `players` and counting per player gives the totals. Novak has no rows in the stacked table, so the inner join drops him.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT p.player_id, p.player_name, COUNT(*) AS grand_slams_count
> FROM players p
> JOIN (
>     SELECT Wimbledon AS player_id FROM championships
>     UNION ALL SELECT Fr_open FROM championships
>     UNION ALL SELECT US_open FROM championships
>     UNION ALL SELECT Au_open FROM championships
> ) AS wins ON wins.player_id = p.player_id
> GROUP BY p.player_id, p.player_name;
> ```

---
[[dbms-126-safe-investment-countries|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-128-football-team-scores|Next →]]

---
course: DBMS
kind: practice
module: 10
module_name: "Subqueries"
order: 128
title: "Football Team Scores"
difficulty: Core
tags: [dbms, dbms-module-10, sql-practice]
status: todo
---
# Football Team Scores

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Problem
> Compute the total points of every team after all matches: a **win** is worth 3 points, a **draw** 1 point, a **loss** 0.
> - Every team appears, including teams with no matches.
> - Order by `num_points` descending, then `team_id` ascending.

## Tables

**teams**

| column | type | notes |
|---|---|---|
| team_id | INT | primary key |
| team_name | VARCHAR(30) |  |

**matches**

| column | type | notes |
|---|---|---|
| match_id | INT | primary key |
| host_team | INT | references teams.team_id |
| guest_team | INT | references teams.team_id |
| host_goals | INT |  |
| guest_goals | INT |  |

## Example

**Input**

**teams**

| team_id | team_name |
|---|---|
| 10 | Leetcode FC |
| 20 | NewYork FC |
| 30 | Atlanta FC |
| 40 | Chicago FC |
| 50 | Toronto FC |

**matches**

| match_id | host_team | guest_team | host_goals | guest_goals |
|---|---|---|---|---|
| 1 | 10 | 20 | 3 | 0 |
| 2 | 30 | 10 | 2 | 2 |
| 3 | 10 | 50 | 5 | 1 |
| 4 | 20 | 30 | 1 | 0 |
| 5 | 50 | 30 | 1 | 0 |

**Output**

| team_id | team_name | num_points |
|---|---|---|
| 10 | Leetcode FC | 7 |
| 20 | NewYork FC | 3 |
| 50 | Toronto FC | 3 |
| 30 | Atlanta FC | 1 |
| 40 | Chicago FC | 0 |

## Hints

> [!tip]- Hint 1
> For one team, the points from a single match depend on whether it was host or guest. A `CASE` expression handles both.

> [!tip]- Hint 2
> A correlated subquery can sum those points over all matches the outer team played; wrap it in `COALESCE(..., 0)` for teams with no matches.

## Approach

> [!note]- Approach
> For each team, the correlated subquery scans the matches it played (`t.team_id IN (host_team, guest_team)`) and adds 3 for a win as host or guest, 1 for a draw, and 0 otherwise. Chicago played no matches, so `SUM` returns NULL and `COALESCE` turns it into 0.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT t.team_id,
>        t.team_name,
>        COALESCE((
>            SELECT SUM(CASE
>                         WHEN m.host_team  = t.team_id AND m.host_goals  > m.guest_goals THEN 3
>                         WHEN m.guest_team = t.team_id AND m.guest_goals > m.host_goals  THEN 3
>                         WHEN m.host_goals = m.guest_goals THEN 1
>                         ELSE 0
>                       END)
>            FROM matches m
>            WHERE t.team_id IN (m.host_team, m.guest_team)
>        ), 0) AS num_points
> FROM teams t
> ORDER BY num_points DESC, t.team_id;
> ```

---
[[dbms-127-tennis-grand-slam-winners|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-129-order-count-per-customer|Next →]]

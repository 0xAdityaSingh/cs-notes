---
course: DBMS
kind: practice
module: 14
module_name: "Window Functions"
order: 186
title: "Track Continuous Periods of Task Failures and Successes"
difficulty: Pro
tags: [dbms, dbms-module-14, sql-practice]
status: todo
---
# Track Continuous Periods of Task Failures and Successes

<span class="badge pro">Pro</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 14: Window Functions</span>

> [!abstract] Problem
> A scheduler writes one row per day to `task_log` with the day's overall result, `'ok'` or `'fail'`. Report every **continuous period** where the result stayed the same: its `state`, `start_date` and `end_date`, ordered by `start_date`.

## Tables

**task_log**

| column | type | notes |
|---|---|---|
| log_date | DATE | primary key, one row per day, no missing days |
| result | VARCHAR | `'ok'` or `'fail'` |

## Example

**Input:** task_log

| log_date | result |
|---|---|
| 2024-01-01 | ok |
| 2024-01-02 | ok |
| 2024-01-03 | fail |
| 2024-01-04 | fail |
| 2024-01-05 | fail |
| 2024-01-06 | ok |
| 2024-01-07 | fail |

**Output:**

| state | start_date | end_date |
|---|---|---|
| ok | 2024-01-01 | 2024-01-02 |
| fail | 2024-01-03 | 2024-01-05 |
| ok | 2024-01-06 | 2024-01-06 |
| fail | 2024-01-07 | 2024-01-07 |

## Hints

> [!tip]- Hint 1
> This is a gaps-and-islands problem: a new island starts whenever `result` differs from the previous day's.

> [!tip]- Hint 2
> Either subtract `ROW_NUMBER() OVER (PARTITION BY result ORDER BY log_date)` from the overall `ROW_NUMBER()` to get a group key, or flag changes with `LAG` and take a running `SUM` of the flags.

## Approach

> [!note]- Approach
> 1. `ROW_NUMBER() OVER (ORDER BY log_date)` numbers all days; `ROW_NUMBER() OVER (PARTITION BY result ORDER BY log_date)` numbers days within each state.
> 2. Their difference stays constant within a run of the same state and changes when the run is interrupted.
> 3. Group by (result, difference) and take `MIN`/`MAX` of the date.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> WITH numbered AS (
>     SELECT log_date, result,
>            ROW_NUMBER() OVER (ORDER BY log_date)
>          - ROW_NUMBER() OVER (PARTITION BY result ORDER BY log_date) AS grp
>     FROM task_log
> )
> SELECT result AS state, MIN(log_date) AS start_date, MAX(log_date) AS end_date
> FROM numbered
> GROUP BY result, grp
> ORDER BY start_date;
> ```

---
[[dbms-185-follow-up-game-activity|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-187-find-the-largest-window-between-user-visits|Next →]]

---
course: DBMS
kind: practice
module: 13
module_name: "Dates and Time"
order: 173
title: "Warmer Days"
difficulty: Core
tags: [dbms, dbms-module-13, sql-practice]
status: todo
---
# Warmer Days

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 13: Dates and Time</span>

> [!abstract] Problem
> Find the `id` of every day whose temperature is **higher than the previous calendar day's** temperature. If the previous day has no record, the day doesn't qualify.
>
> Return `id`, in any order.

## Tables

**Weather**

| column | type | notes |
|---|---|---|
| id | INT | primary key |
| recordDate | DATE | unique |
| temperature | INT | |

## Example

**Weather**

| id | recordDate | temperature |
|---|---|---|
| 1 | 2024-01-01 | 10 |
| 2 | 2024-01-02 | 25 |
| 3 | 2024-01-03 | 20 |
| 4 | 2024-01-04 | 30 |
| 5 | 2024-01-06 | 35 |
| 6 | 2024-01-07 | 33 |

**Output**

| id |
|---|
| 2 |
| 4 |

Day 5 (Jan 6) is warmer than the previous **row**, but Jan 5 has no record, so it doesn't count.

## Hints

> [!tip]- Hint 1
> Compare each row with the row for **exactly one day earlier**, not with the previous row by id.

> [!tip]- Hint 2
> Self-join `Weather` to itself where the dates differ by one day (`DATEDIFF(today, yesterday) = 1`).

## Approach

> [!note]- Approach
> Self-join: `w1` is today, `w2` is yesterday, matched with `DATEDIFF(w1.recordDate, w2.recordDate) = 1`. Keep rows where `w1.temperature > w2.temperature`. Comparing by `id` or by `LAG()` over the previous row would wrongly accept day 5, because a date is missing.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT w1.id
> FROM Weather w1
> JOIN Weather w2
>   ON DATEDIFF(w1.recordDate, w2.recordDate) = 1
> WHERE w1.temperature > w2.temperature;
> ```

---
[[dbms-172-kid-friendly-movies-in-last-month|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-174-restaurant-payment-trends|Next →]]

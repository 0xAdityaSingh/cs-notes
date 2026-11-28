---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 102
title: "Available Seat Streaks"
difficulty: Basic
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Available Seat Streaks

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> A cinema row has seats numbered consecutively; `free = 1` means the seat is available. Report every free seat that is part of a **streak of at least two adjacent free seats**, ordered by `seat_id`.

## Tables

**Cinema**

| column | type | notes |
|---|---|---|
| seat_id | INT | primary key, consecutive |
| free | BOOLEAN | 1 = free, 0 = taken |

## Example

**Cinema**

| seat_id | free |
|---|---|
| 1 | 1 |
| 2 | 0 |
| 3 | 1 |
| 4 | 1 |
| 5 | 1 |
| 6 | 0 |
| 7 | 1 |
| 8 | 1 |

**Output**

| seat_id |
|---|
| 3 |
| 4 |
| 5 |
| 7 |
| 8 |

## Hints

> [!tip]- Hint 1
> A seat qualifies if its left or right neighbour (`seat_id ± 1`) is also free.

> [!tip]- Hint 2
> Self-join `Cinema` on `ABS(c1.seat_id - c2.seat_id) = 1` with both seats free. A seat with two free neighbours matches twice, so use `DISTINCT`.

## Approach

> [!note]- Approach
> Self-join the table to find neighbouring pairs where both seats are free, then return the distinct seat ids in order. Seat 1 is free but its only neighbour (2) is taken, so it's not part of a streak.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT DISTINCT c1.seat_id
> FROM Cinema c1
> JOIN Cinema c2
>   ON ABS(c1.seat_id - c2.seat_id) = 1
>  AND c1.free = 1
>  AND c2.free = 1
> ORDER BY c1.seat_id;
> ```

---
[[dbms-101-low-bonus-employees|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-103-visitors-without-transactions|Next →]]

---
course: DBMS
kind: practice
module: 10
module_name: "Subqueries"
order: 125
title: "Swap Consecutive Seats"
difficulty: Core
tags: [dbms, dbms-module-10, sql-practice]
status: todo
---
# Swap Consecutive Seats

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Problem
> Swap the seats of every two consecutive students (1 ↔ 2, 3 ↔ 4, ...). If the number of students is **odd**, the last student keeps their seat.
> - `id` runs from 1 with no gaps.
> - Return the result ordered by `id`.

## Tables

**seat**

| column | type | notes |
|---|---|---|
| id | INT | primary key, consecutive from 1 |
| student | VARCHAR(30) |  |

## Example

**Input**

**seat**

| id | student |
|---|---|
| 1 | Abbot |
| 2 | Doris |
| 3 | Emerson |
| 4 | Green |
| 5 | Jeames |

**Output**

| id | student |
|---|---|
| 1 | Doris |
| 2 | Abbot |
| 3 | Green |
| 4 | Emerson |
| 5 | Jeames |

## Hints

> [!tip]- Hint 1
> Instead of moving students, compute each student's **new id**: odd ids move up by one, even ids move down by one.

> [!tip]- Hint 2
> The only exception is the last seat when the count is odd. A scalar subquery `(SELECT COUNT(*) FROM seat)` detects it.

## Approach

> [!note]- Approach
> A `CASE` expression assigns the new id: an odd id that equals the total count stays, other odd ids become `id + 1`, and even ids become `id - 1`. Sorting by the new id gives the swapped arrangement.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT CASE
>          WHEN id % 2 = 1 AND id = (SELECT COUNT(*) FROM seat) THEN id
>          WHEN id % 2 = 1 THEN id + 1
>          ELSE id - 1
>        END AS id,
>        student
> FROM seat
> ORDER BY id;
> ```

---
[[dbms-124-top-grade-per-student|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-126-safe-investment-countries|Next →]]

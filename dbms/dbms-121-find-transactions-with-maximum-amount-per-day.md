---
course: DBMS
kind: practice
module: 10
module_name: "Subqueries"
order: 121
title: "Find Transactions with Maximum Amount Per Day"
difficulty: Core
tags: [dbms, dbms-module-10, sql-practice]
status: todo
---
# Find Transactions with Maximum Amount Per Day

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Problem
> Report the IDs of the transactions with the **maximum amount on their day**. If several transactions tie for the maximum on a day, return all of them.
> - `day` is a datetime; compare by calendar date only.
> - Order by `transaction_id`.

## Tables

**transactions**

| column | type | notes |
|---|---|---|
| transaction_id | INT | primary key |
| day | DATETIME | DATETIME |
| amount | INT |  |

## Example

**Input**

**transactions**

| transaction_id | day | amount |
|---|---|---|
| 8 | 2021-04-03 15:57:28 | 57 |
| 9 | 2021-04-28 08:47:25 | 21 |
| 1 | 2021-04-29 13:28:30 | 58 |
| 5 | 2021-04-28 16:39:59 | 40 |
| 6 | 2021-04-29 23:39:28 | 58 |

**Output**

| transaction_id |
|---|
| 1 |
| 5 |
| 6 |
| 8 |

## Hints

> [!tip]- Hint 1
> `DATE(day)` strips the time so transactions can be grouped by calendar day.

> [!tip]- Hint 2
> A correlated subquery can compute the maximum amount for the outer row's date.

## Approach

> [!note]- Approach
> For each transaction, the correlated subquery finds the maximum `amount` among transactions on the same `DATE(day)`. The row is kept if its amount equals that maximum, so on 2021-04-29 both 1 and 6 (amount 58) qualify.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT t.transaction_id
> FROM transactions t
> WHERE t.amount = (
>     SELECT MAX(t2.amount)
>     FROM transactions t2
>     WHERE DATE(t2.day) = DATE(t.day)
> )
> ORDER BY t.transaction_id;
> ```

---
[[dbms-120-find-the-most-recent-order-for-each-product|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-122-incomplete-employee-records|Next →]]

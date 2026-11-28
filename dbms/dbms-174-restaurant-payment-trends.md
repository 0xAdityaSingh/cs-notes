---
course: DBMS
kind: practice
module: 13
module_name: "Dates and Time"
order: 174
title: "Restaurant Payment Trends"
difficulty: Core
tags: [dbms, dbms-module-13, sql-practice]
status: todo
---
# Restaurant Payment Trends

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 13: Dates and Time</span>

> [!abstract] Problem
> A restaurant records every customer payment. Build a **monthly trend report**: for each month, the **total revenue**, the **number of payments**, and the **percentage change in revenue** compared with the previous month (rounded to 2 decimals; `NULL` for the first month).
>
> Return `month` (as `'YYYY-MM'`), `total`, `payments` and `pct_change`, ordered by `month`.

## Tables

**Payments**

| column | type | notes |
|---|---|---|
| payment_id | INT | primary key |
| paid_at | DATETIME | |
| amount | INT | in rupees |

## Example

**Payments**

| payment_id | paid_at | amount |
|---|---|---|
| 1 | 2024-01-05 19:30:00 | 100 |
| 2 | 2024-01-20 13:10:00 | 200 |
| 3 | 2024-02-02 20:45:00 | 150 |
| 4 | 2024-02-14 21:00:00 | 250 |
| 5 | 2024-02-29 12:30:00 | 200 |
| 6 | 2024-03-08 19:15:00 | 450 |

**Output**

| month | total | payments | pct_change |
|---|---|---|---|
| 2024-01 | 300 | 2 | NULL |
| 2024-02 | 600 | 3 | 100.00 |
| 2024-03 | 450 | 1 | -25.00 |

February doubled January's revenue (+100%); March fell from 600 to 450 (−25%).

## Hints

> [!tip]- Hint 1
> Group payments by month using `DATE_FORMAT(paid_at, '%Y-%m')`.

> [!tip]- Hint 2
> `LAG(total) OVER (ORDER BY month)` gives the previous month's total on the same row.

## Approach

> [!note]- Approach
> 1. CTE `monthly`: `GROUP BY DATE_FORMAT(paid_at, '%Y-%m')` with `SUM(amount)` and `COUNT(*)`.
> 2. Outer query: `pct_change = 100 * (total − LAG(total)) / LAG(total)`, rounded to 2 places. LAG is NULL for the first month, so the whole expression is NULL there.
> 3. `ORDER BY month`. The `'YYYY-MM'` text sorts chronologically.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> WITH monthly AS (
>     SELECT DATE_FORMAT(paid_at, '%Y-%m') AS month,
>            SUM(amount)                   AS total,
>            COUNT(*)                      AS payments
>     FROM Payments
>     GROUP BY DATE_FORMAT(paid_at, '%Y-%m')
> )
> SELECT month, total, payments,
>        ROUND(100.0 * (total - LAG(total) OVER (ORDER BY month))
>              / LAG(total) OVER (ORDER BY month), 2) AS pct_change
> FROM monthly
> ORDER BY month;
> ```

---
[[dbms-173-warmer-days|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-175-inactive-sellers|Next →]]

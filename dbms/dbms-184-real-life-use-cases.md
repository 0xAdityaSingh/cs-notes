---
course: DBMS
kind: lesson
module: 14
module_name: "Window Functions"
order: 184
title: "Real-Life Use Cases"
difficulty: Core
tags: [dbms, dbms-module-14]
status: todo
---
# Real-Life Use Cases

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 14: Window Functions</span>

> [!abstract] Concept
> Window functions shine in everyday analytics: **top-N per group**, **running totals**, **period-over-period change**, **deduplication** (keep the latest row per key), **gaps and islands** (streaks), **sessionisation**, and **percent of total**. Most follow one recipe: compute the window column in a CTE, then filter or aggregate outside.

## Key Points

- **Top-N per group:** `ROW_NUMBER()/DENSE_RANK() OVER (PARTITION BY g ORDER BY v DESC)` then `WHERE rn <= N`.
- **Dedup / latest row:** `ROW_NUMBER() OVER (PARTITION BY key ORDER BY updated_at DESC) = 1`.
- **Running total / share:** `SUM(x) OVER (ORDER BY d)` and `x / SUM(x) OVER ()`.
- **Change vs previous:** `x - LAG(x) OVER (PARTITION BY g ORDER BY d)`.
- **Gaps and islands:** `d - ROW_NUMBER() OVER (ORDER BY d)` is constant within a streak of consecutive values.
- **Sessions:** start a new session when the gap from `LAG(ts)` exceeds a threshold, then `SUM(new_session) OVER (ORDER BY ts)` as a session id.

## Example

Latest order per customer, each customer's running spend, and share of all revenue:

```sql
WITH x AS (
    SELECT customer, order_day, amount,
           ROW_NUMBER() OVER (PARTITION BY customer ORDER BY order_day DESC) AS rn,
           SUM(amount)  OVER (PARTITION BY customer ORDER BY order_day)      AS running_spend,
           ROUND(100.0 * amount / SUM(amount) OVER (), 1)                   AS pct_of_total
    FROM orders
)
SELECT customer, order_day, amount, running_spend, pct_of_total,
       CASE WHEN rn = 1 THEN 'latest' ELSE '' END AS flag
FROM x
ORDER BY customer, order_day
```

| customer | order_day | amount | running_spend | pct_of_total | flag |
|---|---|---|---|---|---|
| A | 1 | 50 | 50 | 17.90 |  |
| A | 3 | 70 | 120 | 25.00 |  |
| A | 7 | 40 | 160 | 14.30 | latest |
| B | 3 | 20 | 20 | 7.10 |  |
| B | 8 | 90 | 110 | 32.10 |  |
| B | 9 | 10 | 120 | 3.60 | latest |

```mermaid
flowchart LR
    A[Raw rows] --> B["CTE: add window columns (rank, running sum, lag)"]
    B --> C["Outer query: filter / aggregate on them"]
    C --> D[Answer]
```

## Interview Questions

> [!question]- How do you remove duplicate rows, keeping the newest per key?
> ROW_NUMBER() OVER (PARTITION BY key ORDER BY updated_at DESC) in a CTE, then keep (or DELETE the complement of) rows where it equals 1.

> [!question]- How do you find streaks of consecutive days?
> Compute day − ROW_NUMBER() OVER (PARTITION BY user ORDER BY day). It's constant within a run of consecutive days, so GROUP BY that value to get each streak's start, end and length.

> [!question]- How do you compute each row's percentage of the total?
> 100.0 * x / SUM(x) OVER (), or SUM(x) OVER (PARTITION BY g) for percentage within a group.

---
[[dbms-183-named-windows|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-185-follow-up-game-activity|Next →]]

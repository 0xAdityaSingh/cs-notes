---
course: DBMS
kind: lesson
module: 14
module_name: "Window Functions"
order: 179
title: "Offset Functions"
difficulty: Core
tags: [dbms, dbms-module-14]
status: todo
---
# Offset Functions

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 14: Window Functions</span>

> [!abstract] Concept
> **Offset functions** read a value from another row of the same partition, relative to the current row: `LAG(col, n, default)` looks **n rows back**, `LEAD(col, n, default)` looks **n rows ahead**. They replace self-joins for "compare with the previous row" problems: day-over-day change, gaps between events, next status.

## Key Points

- `LAG(x)` = value of x in the previous row (offset 1 by default); `LEAD(x)` = next row.
- Optional third argument is the default when there is no such row (otherwise NULL).
- They need `ORDER BY` inside `OVER`; with `PARTITION BY`, they never cross partition boundaries.
- Frames are ignored: offsets are always relative to the partition's ordering.
- Typical uses: deltas (`x - LAG(x)`), session gaps, detecting status changes (`status <> LAG(status)`).

## Example

Daily totals and the change from the previous day:

```sql
WITH daily AS (
    SELECT day, SUM(amount) AS total FROM sales GROUP BY day
)
SELECT day, total,
       LAG(total)        OVER (ORDER BY day) AS prev_total,
       total - LAG(total) OVER (ORDER BY day) AS change,
       LEAD(total, 1, 0) OVER (ORDER BY day) AS next_total
FROM daily
```

| day | total | prev_total | change | next_total |
|---|---|---|---|---|
| 1 | 10 | NULL | NULL | 25 |
| 2 | 25 | 10 | 15 | 30 |
| 3 | 30 | 25 | 5 | 15 |
| 4 | 15 | 30 | -15 | 0 |

Day 1 has no previous row, so `LAG` is NULL. Day 4 has no next row, so `LEAD` returns the default 0.

## Interview Questions

> [!question]- What do LAG and LEAD do?
> They return a column's value from a row a given number of positions before (LAG) or after (LEAD) the current row within the ordered partition.

> [!question]- How do you handle the first row where LAG has nothing to read?
> Pass a default as the third argument, e.g. LAG(x, 1, 0), or wrap it in COALESCE.

> [!question]- How would you find the gap in days between consecutive logins per user?
> DATEDIFF(login_date, LAG(login_date) OVER (PARTITION BY user_id ORDER BY login_date)) in MySQL.

---
[[dbms-178-ranking-functions|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-180-window-frames|Next →]]

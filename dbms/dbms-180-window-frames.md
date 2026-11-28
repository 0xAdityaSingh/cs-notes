---
course: DBMS
kind: lesson
module: 14
module_name: "Window Functions"
order: 180
title: "Window Frames"
difficulty: Core
tags: [dbms, dbms-module-14]
status: todo
---
# Window Frames

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 14: Window Functions</span>

> [!abstract] Concept
> A **frame** is the slice of the partition that an aggregate or value function sees from the current row. You write it as `ROWS` (count physical rows) or `RANGE` (rows whose sort key is within a distance, peers included) `BETWEEN start AND end`, using `UNBOUNDED PRECEDING`, `n PRECEDING`, `CURRENT ROW`, `n FOLLOWING`, `UNBOUNDED FOLLOWING`.

## Key Points

- Default with `ORDER BY`: `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` (peers included).
- Default without `ORDER BY`: the whole partition.
- `ROWS` treats tied rows separately; `RANGE` treats them as a group. This is the classic running-total surprise.
- Moving average: `AVG(x) OVER (ORDER BY d ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)`.
- Ranking and offset functions ignore frames.
- MySQL 8 supports `ROWS` and `RANGE` (numeric/interval offsets for RANGE need a single numeric/date ORDER BY key).

## Example

Day 2 has two sales, so they are peers under `RANGE`:

```sql
SELECT day, amount,
       SUM(amount) OVER (ORDER BY day, amount DESC ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS rows_total,
       SUM(amount) OVER (ORDER BY day RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS range_total,
       SUM(amount) OVER (ORDER BY day, amount DESC ROWS BETWEEN 1 PRECEDING AND 1 FOLLOWING) AS around
FROM sales
ORDER BY day, amount DESC
```

| day | amount | rows_total | range_total | around |
|---|---|---|---|---|
| 1 | 10 | 10 | 10 | 30 |
| 2 | 20 | 30 | 35 | 35 |
| 2 | 5 | 35 | 35 | 55 |
| 3 | 30 | 65 | 65 | 50 |
| 4 | 15 | 80 | 80 | 45 |

With `ROWS` the two day-2 rows get different running totals (30, 35) (the `amount DESC` tiebreaker fixes their order); with `RANGE` both get 35 because the frame includes all peers. `around` sums the previous, current and next row.

## Interview Questions

> [!question]- ROWS vs RANGE?
> ROWS counts physical rows around the current one. RANGE includes all rows whose ORDER BY value falls within the range, so tied rows (peers) are always included together.

> [!question]- Why can a running total show the same value on two rows?
> The default frame is RANGE … CURRENT ROW, so rows with equal ORDER BY values are peers and are summed together. Use ROWS or add a tiebreaker to get a strict running total.

> [!question]- Write a 3-row moving average.
> AVG(x) OVER (ORDER BY d ROWS BETWEEN 2 PRECEDING AND CURRENT ROW).

---
[[dbms-179-offset-functions|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-181-value-window-functions|Next →]]

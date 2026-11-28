---
course: DBMS
kind: lesson
module: 13
module_name: "Dates and Time"
order: 167
title: "Filtering with Date Ranges"
difficulty: Basic
tags: [dbms, dbms-module-13]
status: todo
---
# Filtering with Date Ranges

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 13: Dates and Time</span>

> [!abstract] Concept
> Filtering by a date range sounds trivial, but it's where most date bugs live. The safe pattern is a **half-open range**: `col >= start AND col < next_day_after_end`. It works for both `DATE` and `DATETIME` columns and lets MySQL use an index. `BETWEEN` is inclusive on both ends, which silently drops rows on the last day for `DATETIME` columns.

## Key Points

- `'2024-03-31'` compared with a DATETIME means `'2024-03-31 00:00:00'`: midnight at the **start** of that day.
- So `created_at BETWEEN '2024-03-01' AND '2024-03-31'` **misses** everything after midnight on March 31.
- Half-open range: `created_at >= '2024-03-01' AND created_at < '2024-04-01'`. Correct for any time of day.
- Relative windows: `created_at >= CURDATE() - INTERVAL 7 DAY` for the last 7 days.
- `WHERE DATE(created_at) = '2024-03-31'` is correct but can't use an index on `created_at`.
- Be explicit about whether "last 30 days" includes today.

## Example

Orders on 2024-03-31 at 15:00 are lost with `BETWEEN`:

```sql
-- Bug: stops at 2024-03-31 00:00:00
SELECT * FROM orders
WHERE created_at BETWEEN '2024-03-01' AND '2024-03-31';

-- Correct: everything in March, any time of day, index-friendly
SELECT * FROM orders
WHERE created_at >= '2024-03-01'
  AND created_at <  '2024-04-01';

-- Last 7 days including today
SELECT * FROM orders
WHERE created_at >= CURDATE() - INTERVAL 6 DAY;
```

| created_at | BETWEEN '2024-03-01' AND '2024-03-31' | >= '2024-03-01' AND < '2024-04-01' |
|---|---|---|
| 2024-03-01 00:00:00 | included | included |
| 2024-03-15 10:20:00 | included | included |
| 2024-03-31 00:00:00 | included | included |
| 2024-03-31 15:00:00 | **missed** | included |
| 2024-04-01 00:00:00 | excluded | excluded |

## Interview Questions

> [!question]- Why can `BETWEEN '2024-03-01' AND '2024-03-31'` miss rows?
> On a DATETIME column the upper bound means 2024-03-31 00:00:00, so any row later on March 31 falls outside the range.

> [!question]- What is a half-open date range and why use it?
> `col >= start AND col < end`, where end is the first moment after the range. It includes every time on the last day, never double-counts adjacent ranges, and can use an index.

> [!question]- Why avoid `WHERE DATE(created_at) = '2024-03-31'` on large tables?
> Applying DATE() to the column makes the predicate non-sargable, so MySQL can't use an index on created_at and must scan. Use `created_at >= '2024-03-31' AND created_at < '2024-04-01'`.

---
[[dbms-166-date-and-time-part-extraction-using-year-month-day-hour-minute-and-second|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-168-finding-first-and-latest-events|Next →]]

---
course: DBMS
kind: lesson
module: 13
module_name: "Dates and Time"
order: 165
title: "Dates: Functions and Filtering"
difficulty: Core
tags: [dbms, dbms-module-13]
status: todo
---
# Dates: Functions and Filtering

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 13: Dates and Time</span>

> [!abstract] Concept
> Dates and times are some of the most queried columns: "orders this month", "users inactive for 30 days", "latest login". MySQL stores them in dedicated types (`DATE`, `DATETIME`, `TIMESTAMP`, `TIME`, `YEAR`) and provides functions to **extract parts**, **shift** dates, **compute differences**, **format** them and get the **current** time. Getting comparisons right, especially at day boundaries, is the main skill.

## Key Points

- `DATE` = `'YYYY-MM-DD'`; `DATETIME` = `'YYYY-MM-DD hh:mm:ss'` (no time zone); `TIMESTAMP` is stored in UTC and converted to the session time zone.
- Extract parts: `YEAR()`, `MONTH()`, `DAY()`, `HOUR()`, `DAYNAME()`, `EXTRACT(unit FROM d)`.
- Shift: `DATE_ADD(d, INTERVAL 7 DAY)`, `DATE_SUB(d, INTERVAL 1 MONTH)`, or `d + INTERVAL 1 DAY`.
- Difference: `DATEDIFF(a, b)` (days) and `TIMESTAMPDIFF(unit, start, end)`.
- Format: `DATE_FORMAT(d, '%Y-%m')`; parse: `STR_TO_DATE('15/03/2024', '%d/%m/%Y')`.
- Prefer **range filters** (`d >= '2024-03-01' AND d < '2024-04-01'`) over wrapping the column in a function: they're correct for DATETIME and can use an index.

## Example

```sql
SELECT order_id,
       DATE(created_at)                    AS order_day,
       DATE_FORMAT(created_at, '%Y-%m')    AS order_month,
       DATEDIFF(CURDATE(), created_at)     AS days_ago,
       created_at + INTERVAL 7 DAY         AS return_deadline
FROM orders
WHERE created_at >= '2024-03-01'
  AND created_at <  '2024-04-01';           -- all of March, index-friendly
```

| Need | Function |
|---|---|
| Part of a date | `YEAR()`, `MONTH()`, `DAY()`, `EXTRACT()` |
| Add / subtract time | `DATE_ADD`, `DATE_SUB`, `+ INTERVAL` |
| Gap between dates | `DATEDIFF`, `TIMESTAMPDIFF` |
| Display as text | `DATE_FORMAT` |
| Text to date | `STR_TO_DATE` |
| Now | `NOW()`, `CURDATE()`, `CURRENT_TIMESTAMP` |

## Interview Questions

> [!question]- DATETIME vs TIMESTAMP in MySQL?
> DATETIME stores the literal date and time with no time zone (range 1000–9999). TIMESTAMP is stored as UTC and converted to and from the session time zone (range 1970–2038), so the same row can display differently for users in different time zones.

> [!question]- Why is `WHERE YEAR(created_at) = 2024` worse than a range filter?
> Wrapping the column in a function prevents MySQL from using an index on created_at, so it scans every row. `created_at >= '2024-01-01' AND created_at < '2025-01-01'` gives the same rows and can use the index.

> [!question]- How do you add 30 days to a date in MySQL?
> `DATE_ADD(d, INTERVAL 30 DAY)` or simply `d + INTERVAL 30 DAY`.

---
[[dbms-164-find-missing-subtasks-for-each-task|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-166-date-and-time-part-extraction-using-year-month-day-hour-minute-and-second|Next →]]

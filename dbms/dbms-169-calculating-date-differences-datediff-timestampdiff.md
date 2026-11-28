---
course: DBMS
kind: lesson
module: 13
module_name: "Dates and Time"
order: 169
title: "Calculating Date Differences (DATEDIFF, TIMESTAMPDIFF)"
difficulty: Core
tags: [dbms, dbms-module-13]
status: todo
---
# Calculating Date Differences (DATEDIFF, TIMESTAMPDIFF)

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 13: Dates and Time</span>

> [!abstract] Concept
> **`DATEDIFF(end, start)`** returns the number of **days** between two dates, **ignoring the time part**. **`TIMESTAMPDIFF(unit, start, end)`** returns the difference in any unit (`SECOND`, `MINUTE`, `HOUR`, `DAY`, `WEEK`, `MONTH`, `YEAR`), counting only **complete** units. Note the opposite argument orders: DATEDIFF puts the later date **first**; TIMESTAMPDIFF puts the earlier one first.

## Key Points

- `DATEDIFF(a, b)` = a − b in days: positive when `a` is later.
- DATEDIFF uses only the date part: `DATEDIFF('2024-03-16 01:00', '2024-03-15 23:00')` = 1, though only 2 hours passed.
- `TIMESTAMPDIFF(unit, start, end)` = end − start, truncated to whole units.
- Age in years: `TIMESTAMPDIFF(YEAR, birth_date, CURDATE())`. It handles birthdays correctly; `DATEDIFF / 365` doesn't.
- Results are negative when the "end" argument is earlier.
- For durations under a day (sessions, SLAs) use `TIMESTAMPDIFF(MINUTE/SECOND, ...)`.

## Example

```sql
SELECT DATEDIFF('2024-03-15', '2024-02-28');                        -- 16  (2024 is a leap year)
SELECT DATEDIFF('2024-03-16 01:00:00', '2024-03-15 23:00:00');      -- 1   (time ignored)
SELECT TIMESTAMPDIFF(HOUR, '2024-03-15 23:00:00', '2024-03-16 01:00:00');  -- 2
SELECT TIMESTAMPDIFF(HOUR, '2024-03-15 08:00:00', '2024-03-16 10:30:00');  -- 26  (26.5 truncated)
SELECT TIMESTAMPDIFF(YEAR, '2000-06-15', '2024-06-14');             -- 23  (birthday not reached)
```

**Days since each customer's last order**:

```sql
SELECT customer_id, DATEDIFF(CURDATE(), MAX(order_date)) AS days_inactive
FROM orders
GROUP BY customer_id
HAVING days_inactive > 90;
```

## Interview Questions

> [!question]- What's the difference in argument order between DATEDIFF and TIMESTAMPDIFF?
> DATEDIFF(end, start) takes the later date first; TIMESTAMPDIFF(unit, start, end) takes the earlier one first. Both return a positive number when end is after start.

> [!question]- What does `DATEDIFF('2024-03-16 01:00:00', '2024-03-15 23:00:00')` return, and why?
> 1. DATEDIFF discards the time part and compares only the calendar dates, even though just 2 hours separate the values.

> [!question]- How do you compute someone's age correctly?
> `TIMESTAMPDIFF(YEAR, birth_date, CURDATE())`, which counts only complete years. Dividing DATEDIFF by 365 drifts with leap years and is off around birthdays.

---
[[dbms-168-finding-first-and-latest-events|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-170-current-date-and-time|Next →]]

---
course: DBMS
kind: lesson
module: 13
module_name: "Dates and Time"
order: 166
title: "Date and Time Part Extraction Using YEAR(), MONTH(), DAY(), HOUR(), MINUTE(), and SECOND()"
difficulty: Basic
tags: [dbms, dbms-module-13]
status: todo
---
# Date and Time Part Extraction Using YEAR(), MONTH(), DAY(), HOUR(), MINUTE(), and SECOND()

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 13: Dates and Time</span>

> [!abstract] Concept
> Extraction functions pull a **single component** out of a date or datetime value: `YEAR()`, `MONTH()`, `DAY()`, `HOUR()`, `MINUTE()`, `SECOND()`. They're used for grouping ("orders per month"), reporting ("logins per hour of day") and simple filters. `EXTRACT(unit FROM value)` is the standard-SQL form of the same thing.

## Key Points

- Each returns an **integer**: `MONTH('2024-03-15')` → `3`, not `'03'`.
- `DAYOFWEEK()` returns 1 = Sunday … 7 = Saturday; `WEEKDAY()` returns 0 = Monday … 6 = Sunday.
- `DAYNAME()` / `MONTHNAME()` return names (depend on `lc_time_names`).
- `EXTRACT(YEAR_MONTH FROM d)` → `202403`, handy for monthly grouping.
- Grouping by `YEAR()` and `MONTH()` together avoids mixing March 2023 with March 2024.
- For filtering, prefer date ranges: functions on the column block index use.

## Example

```sql
SELECT
    YEAR('2024-03-15 14:35:20')    AS y,     -- 2024
    MONTH('2024-03-15 14:35:20')   AS m,     -- 3
    DAY('2024-03-15 14:35:20')     AS d,     -- 15
    HOUR('2024-03-15 14:35:20')    AS h,     -- 14
    MINUTE('2024-03-15 14:35:20')  AS mi,    -- 35
    SECOND('2024-03-15 14:35:20')  AS s,     -- 20
    DAYNAME('2024-03-15')          AS day;   -- Friday
```

**Logins per hour of day**:

```sql
SELECT HOUR(login_at) AS hour_of_day, COUNT(*) AS logins
FROM logins
GROUP BY HOUR(login_at)
ORDER BY hour_of_day;
```

**Revenue per month** (year and month together):

```sql
SELECT YEAR(created_at) AS yr, MONTH(created_at) AS mon, SUM(amount) AS revenue
FROM orders
GROUP BY YEAR(created_at), MONTH(created_at)
ORDER BY yr, mon;
```

## Interview Questions

> [!question]- What does `MONTH('2024-03-15')` return?
> The integer 3. To get a zero-padded string use `DATE_FORMAT(d, '%m')`, which returns '03'.

> [!question]- Why group by both YEAR() and MONTH() instead of just MONTH()?
> MONTH() alone merges the same month from different years (March 2023 and March 2024) into one group.

> [!question]- Difference between DAYOFWEEK() and WEEKDAY()?
> DAYOFWEEK() returns 1 for Sunday through 7 for Saturday (ODBC standard). WEEKDAY() returns 0 for Monday through 6 for Sunday.

---
[[dbms-165-dates-functions-and-filtering|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-167-filtering-with-date-ranges|Next →]]

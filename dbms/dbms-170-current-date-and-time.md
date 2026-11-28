---
course: DBMS
kind: lesson
module: 13
module_name: "Dates and Time"
order: 170
title: "Current Date and Time"
difficulty: Basic
tags: [dbms, dbms-module-13]
status: todo
---
# Current Date and Time

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 13: Dates and Time</span>

> [!abstract] Concept
> MySQL provides functions for the **current** moment: `NOW()` (date and time), `CURDATE()` (date only), `CURTIME()` (time only) and `UTC_TIMESTAMP()`. They're used for defaults, audit columns and relative filters like "in the last 24 hours". `NOW()` is fixed for the **whole statement**, while `SYSDATE()` returns the time at the moment it's evaluated.

## Key Points

- `NOW()` = `CURRENT_TIMESTAMP` = `'YYYY-MM-DD hh:mm:ss'` in the session time zone.
- `CURDATE()` = `CURRENT_DATE` → today's date; `CURTIME()` → current time.
- `UTC_TIMESTAMP()` → current time in UTC regardless of session settings.
- `NOW()` returns the statement's start time everywhere in the statement; `SYSDATE()` changes during execution (and is unsafe for replication).
- Column defaults: `created_at DATETIME DEFAULT CURRENT_TIMESTAMP`, `updated_at ... ON UPDATE CURRENT_TIMESTAMP`.
- Relative filters: `created_at >= NOW() - INTERVAL 24 HOUR` (last 24 hours) vs `>= CURDATE()` (since midnight today).

## Example

```sql
SELECT NOW(), CURDATE(), CURTIME(), UTC_TIMESTAMP();

CREATE TABLE audit_log (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    action     VARCHAR(50),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Last 24 hours (rolling window)
SELECT * FROM audit_log WHERE created_at >= NOW() - INTERVAL 24 HOUR;

-- Today since midnight
SELECT * FROM audit_log WHERE created_at >= CURDATE();
```

## Interview Questions

> [!question]- Difference between NOW() and CURDATE()?
> NOW() returns the current date and time; CURDATE() returns only the date. Comparing `created_at >= CURDATE()` means 'since midnight today', while `>= NOW() - INTERVAL 1 DAY` means 'the last 24 hours'.

> [!question]- NOW() vs SYSDATE()?
> NOW() is evaluated once and is constant for the whole statement; SYSDATE() returns the actual time each time it's called, so it can differ within one query and breaks statement-based replication.

> [!question]- How do you make MySQL fill created_at and updated_at automatically?
> Declare `created_at DATETIME DEFAULT CURRENT_TIMESTAMP` and `updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP`.

---
[[dbms-169-calculating-date-differences-datediff-timestampdiff|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-171-latest-2020-login|Next →]]

---
course: DBMS
kind: lesson
module: 13
module_name: "Dates and Time"
order: 168
title: "Finding First and Latest Events"
difficulty: Basic
tags: [dbms, dbms-module-13]
status: todo
---
# Finding First and Latest Events

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 13: Dates and Time</span>

> [!abstract] Concept
> "When did each user first sign up / last log in?" is a classic question. For just the **timestamp**, use `MIN()` / `MAX()` with `GROUP BY`. When you need the **whole row** of that first or latest event (which device, which page), rank the rows with `ROW_NUMBER()` and keep rank 1, or join back to the `MIN`/`MAX` result.

## Key Points

- Timestamp only: `SELECT user_id, MIN(event_time), MAX(event_time) FROM events GROUP BY user_id`.
- Whole row: `ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY event_time DESC)` = 1 → latest event.
- Ties: `ROW_NUMBER` picks one arbitrarily; `RANK` returns all tied rows. Add a tie-breaker column for determinism.
- Older alternative: join to a `GROUP BY` subquery on `(user_id, MAX(event_time))`.
- `ORDER BY event_time DESC LIMIT 1` finds the latest for **one** user, not per user.

## Example

**events**

| user_id | event_time | device |
|---|---|---|
| 1 | 2024-01-05 09:00:00 | web |
| 1 | 2024-02-10 18:30:00 | ios |
| 2 | 2024-01-20 08:15:00 | android |
| 2 | 2024-01-20 12:00:00 | web |
| 3 | 2024-03-01 07:45:00 | ios |

```sql
-- First and latest timestamps
SELECT user_id, MIN(event_time) AS first_seen, MAX(event_time) AS last_seen
FROM events
GROUP BY user_id;
```

| user_id | first_seen | last_seen |
|---|---|---|
| 1 | 2024-01-05 09:00:00 | 2024-02-10 18:30:00 |
| 2 | 2024-01-20 08:15:00 | 2024-01-20 12:00:00 |
| 3 | 2024-03-01 07:45:00 | 2024-03-01 07:45:00 |

```sql
-- Latest event row (with its device) per user
WITH ranked AS (
    SELECT user_id, event_time, device,
           ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY event_time DESC) AS rn
    FROM events
)
SELECT user_id, event_time, device FROM ranked WHERE rn = 1;
```

| user_id | event_time | device |
|---|---|---|
| 1 | 2024-02-10 18:30:00 | ios |
| 2 | 2024-01-20 12:00:00 | web |
| 3 | 2024-03-01 07:45:00 | ios |

## Interview Questions

> [!question]- Why can't you just add `device` to `SELECT user_id, MAX(event_time), device ... GROUP BY user_id`?
> `device` isn't aggregated or grouped, so under ONLY_FULL_GROUP_BY MySQL rejects it, and without that mode it returns a device from an arbitrary row, not necessarily the latest one.

> [!question]- How do you get the latest row per group with window functions?
> Number rows within each group in descending time order with `ROW_NUMBER() OVER (PARTITION BY group ORDER BY time DESC)` in a CTE, then keep rows where the number is 1.

> [!question]- ROW_NUMBER vs RANK for 'latest event'?
> ROW_NUMBER returns exactly one row per group even when two events share the same timestamp; RANK returns all tied rows. Pick based on whether ties should all appear.

---
[[dbms-167-filtering-with-date-ranges|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-169-calculating-date-differences-datediff-timestampdiff|Next →]]

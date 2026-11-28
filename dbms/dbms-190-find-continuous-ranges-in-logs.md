---
course: DBMS
kind: practice
module: 14
module_name: "Window Functions"
order: 190
title: "Find Continuous Ranges in Logs"
difficulty: Core
tags: [dbms, dbms-module-14, sql-practice]
status: todo
---
# Find Continuous Ranges in Logs

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 14: Window Functions</span>

> [!abstract] Problem
> The `logs` table holds IDs of log entries that were kept; some IDs in between were deleted. Report the **continuous ranges** of IDs as `start_id` and `end_id`, ordered by `start_id`.

## Tables

**logs**

| column | type | notes |
|---|---|---|
| log_id | INT | primary key |

## Example

**Input:** logs

| log_id |
|---|
| 1 |
| 2 |
| 3 |
| 7 |
| 8 |
| 10 |

**Output:**

| start_id | end_id |
|---|---|
| 1 | 3 |
| 7 | 8 |
| 10 | 10 |

## Hints

> [!tip]- Hint 1
> In a run of consecutive IDs, `log_id - ROW_NUMBER() OVER (ORDER BY log_id)` is the same for every row.

> [!tip]- Hint 2
> Group by that difference and take `MIN` and `MAX`.

## Approach

> [!note]- Approach
> Number the IDs in order with `ROW_NUMBER()`. Within a consecutive run both the ID and the row number go up by 1, so their difference is constant; a gap in IDs changes it. Grouping by the difference gives one group per range.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT MIN(log_id) AS start_id, MAX(log_id) AS end_id
> FROM (
>     SELECT log_id, log_id - ROW_NUMBER() OVER (ORDER BY log_id) AS grp
>     FROM logs
> ) t
> GROUP BY grp
> ORDER BY start_id;
> ```

---
[[dbms-189-top-ratings-in-feb-2020|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-191-most-experienced-employees-in-each-project|Next →]]

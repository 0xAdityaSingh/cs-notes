---
course: DBMS
kind: practice
module: 7
module_name: "Aggregation and Analysis"
order: 57
title: "Employee Work Time Summary"
difficulty: Basic
tags: [dbms, dbms-module-7, sql-practice]
status: todo
---
# Employee Work Time Summary

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 7: Aggregation and Analysis</span>

> [!abstract] Problem
> Each row is one office visit: an employee entered at minute `in_time` and left at minute `out_time` of `event_day`. An employee can visit several times a day.
>
> For every employee and day, return the **total minutes spent in the office** as `total_time`, with columns `day`, `emp_id`, `total_time`, in any order.

## Tables

**Employees**

| column | type | notes |
|---|---|---|
| emp_id | INT | |
| event_day | DATE | |
| in_time | INT | minute of the day, 1–1440 |
| out_time | INT | > in_time |

## Example

**Input**

**Employees**

| emp_id | event_day | in_time | out_time |
|---|---|---|---|
| 1 | 2020-11-28 | 4 | 32 |
| 1 | 2020-11-28 | 55 | 200 |
| 1 | 2020-12-03 | 1 | 42 |
| 2 | 2020-11-28 | 3 | 33 |
| 2 | 2020-12-09 | 47 | 74 |

**Output**

| day | emp_id | total_time |
|---|---|---|
| 2020-11-28 | 1 | 173 |
| 2020-11-28 | 2 | 30 |
| 2020-12-03 | 1 | 41 |
| 2020-12-09 | 2 | 27 |

Employee 1 on 2020-11-28: (32 − 4) + (200 − 55) = 28 + 145 = 173.

## Hints

> [!tip]- Hint 1
> Each visit's duration is `out_time - in_time`.

> [!tip]- Hint 2
> Group by both the day and the employee, then add up the durations.

## Approach

> [!note]- Approach
> Compute the duration per row inside `SUM`, and group by `(event_day, emp_id)`: `SUM(out_time - in_time)`.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT event_day AS day, emp_id, SUM(out_time - in_time) AS total_time
> FROM Employees
> GROUP BY event_day, emp_id;
> ```

---
[[dbms-056-first-login-analysis|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-058-unique-subjects-per-teacher|Next →]]

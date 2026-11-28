---
course: DBMS
kind: practice
module: 12
module_name: "CTEs and Temp Structures"
order: 164
title: "Find Missing Subtasks for Each Task"
difficulty: Pro
tags: [dbms, dbms-module-12, sql-practice]
status: todo
---
# Find Missing Subtasks for Each Task

<span class="badge pro">Pro</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 12: CTEs and Temp Structures</span>

> [!abstract] Problem
> Every task is split into subtasks numbered `1` to `subtasks_count`. The `Executed` table lists the subtasks that have already run. Find every **subtask that has not been executed**.
>
> Return `task_id` and `subtask_id`, in any order.

## Tables

**Tasks**

| column | type | notes |
|---|---|---|
| task_id | INT | primary key |
| subtasks_count | INT | between 2 and 20 |

**Executed**

| column | type | notes |
|---|---|---|
| task_id | INT | |
| subtask_id | INT | 1 ≤ subtask_id ≤ subtasks_count |

## Example

**Tasks**

| task_id | subtasks_count |
|---|---|
| 1 | 3 |
| 2 | 2 |
| 3 | 4 |

**Executed**

| task_id | subtask_id |
|---|---|
| 1 | 2 |
| 3 | 1 |
| 3 | 2 |
| 3 | 3 |
| 3 | 4 |

**Output**

| task_id | subtask_id |
|---|---|
| 1 | 1 |
| 1 | 3 |
| 2 | 1 |
| 2 | 2 |

Task 1 ran only subtask 2, task 2 ran nothing, and task 3 ran everything.

## Hints

> [!tip]- Hint 1
> The missing rows don't exist anywhere yet: you need to generate every possible (task, subtask) pair first.

> [!tip]- Hint 2
> A recursive CTE can produce the numbers 1 to the largest `subtasks_count`. Join it to `Tasks`, then anti-join `Executed`.

## Approach

> [!note]- Approach
> 1. Recursive CTE `nums`: start at 1 and add 1 until reaching `MAX(subtasks_count)`.
> 2. Join `Tasks` to `nums` on `subtask_id <= subtasks_count` to list every expected subtask.
> 3. `LEFT JOIN Executed` and keep rows where no execution matched (`e.task_id IS NULL`).

## Solution

> [!success]- SQL (MySQL)
> ```sql
> WITH RECURSIVE nums AS (
>     SELECT 1 AS subtask_id
>     UNION ALL
>     SELECT subtask_id + 1
>     FROM nums
>     WHERE subtask_id < (SELECT MAX(subtasks_count) FROM Tasks)
> )
> SELECT t.task_id, n.subtask_id
> FROM Tasks t
> JOIN nums n ON n.subtask_id <= t.subtasks_count
> LEFT JOIN Executed e
>        ON e.task_id = t.task_id AND e.subtask_id = n.subtask_id
> WHERE e.task_id IS NULL;
> ```

---
[[dbms-163-most-frequently-ordered-product-s-for-each-customer|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-165-dates-functions-and-filtering|Next →]]

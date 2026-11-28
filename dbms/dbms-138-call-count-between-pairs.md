---
course: DBMS
kind: practice
module: 11
module_name: "Functions (Math and Conditional)"
order: 138
title: "Call Count Between Pairs"
difficulty: Core
tags: [dbms, dbms-module-11, sql-practice]
status: todo
---
# Call Count Between Pairs

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Problem
> A table `calls` logs phone calls between people. For every **pair of people** who talked, report the number of calls between them and their total call duration, **regardless of who called whom**.
> - Report `person1 < person2` for each pair.
> - Return the result in any order.

## Tables

**calls**

| column | type | notes |
|---|---|---|
| from_id | INT | caller |
| to_id | INT | receiver, never equal to `from_id` |
| duration | INT | seconds |

The table can contain duplicate rows.

## Example

**calls**

| from_id | to_id | duration |
|---|---|---|
| 1 | 2 | 59 |
| 2 | 1 | 11 |
| 1 | 3 | 20 |
| 3 | 4 | 100 |
| 3 | 4 | 200 |
| 3 | 4 | 200 |
| 4 | 3 | 499 |

**Output**

| person1 | person2 | call_count | total_duration |
|---|---|---|---|
| 1 | 2 | 2 | 70 |
| 1 | 3 | 1 | 20 |
| 3 | 4 | 4 | 999 |

Calls 1 → 2 and 2 → 1 belong to the same pair (1, 2).

## Hints

> [!tip]- Hint 1
> (1, 2) and (2, 1) should land in the same group. How can you rewrite every row so the smaller id always comes first?

> [!tip]- Hint 2
> `LEAST(from_id, to_id)` and `GREATEST(from_id, to_id)` give the normalised pair. Group by both and aggregate.

## Approach

> [!note]- Approach
> Normalise each call to `(LEAST(from_id, to_id), GREATEST(from_id, to_id))`, so both directions map to the same pair. Then `GROUP BY` that pair and use `COUNT(*)` and `SUM(duration)`.
>
> **Time:** one scan plus grouping, O(n log n) or O(n) with hash grouping.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT LEAST(from_id, to_id)    AS person1,
>        GREATEST(from_id, to_id) AS person2,
>        COUNT(*)                 AS call_count,
>        SUM(duration)            AS total_duration
> FROM calls
> GROUP BY person1, person2;
> ```

---
[[dbms-137-null-handling-in-sql-is-null-is-not-null-if-null-and-coalesce|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-139-case-conditional-logic|Next →]]

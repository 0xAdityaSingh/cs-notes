---
course: DBMS
kind: practice
module: 11
module_name: "Functions (Math and Conditional)"
order: 147
title: "Apples vs Oranges"
difficulty: Core
tags: [dbms, dbms-module-11, sql-practice]
status: todo
---
# Apples vs Oranges

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Problem
> A shop sells **apples** and **oranges** every day. For each day, report the **difference** between the number of apples and oranges sold (`apples - oranges`).
> - Return `sale_date` and `diff`, ordered by `sale_date`.

## Tables

**sales**

| column | type | notes |
|---|---|---|
| sale_date | DATE | |
| fruit | VARCHAR | `'apples'` or `'oranges'` |
| sold_num | INT | |

`(sale_date, fruit)` is the primary key; every day has both fruits.

## Example

**sales**

| sale_date | fruit | sold_num |
|---|---|---|
| 2020-05-01 | apples | 10 |
| 2020-05-01 | oranges | 8 |
| 2020-05-02 | apples | 15 |
| 2020-05-02 | oranges | 15 |
| 2020-05-03 | apples | 20 |
| 2020-05-03 | oranges | 0 |
| 2020-05-04 | apples | 15 |
| 2020-05-04 | oranges | 16 |

**Output**

| sale_date | diff |
|---|---|
| 2020-05-01 | 2 |
| 2020-05-02 | 0 |
| 2020-05-03 | 20 |
| 2020-05-04 | -1 |

## Hints

> [!tip]- Hint 1
> Group by `sale_date`. You need apples counted positive and oranges counted negative.

> [!tip]- Hint 2
> `SUM(CASE WHEN fruit = 'apples' THEN sold_num ELSE -sold_num END)` gives the difference in one aggregate.

## Approach

> [!note]- Approach
> Conditional aggregation: inside `SUM`, a CASE adds apples and subtracts oranges, so the group total is exactly `apples - oranges`. No self-join is needed.
>
> **Time:** O(n log n) for grouping and sorting.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT sale_date,
>        SUM(CASE WHEN fruit = 'apples' THEN sold_num ELSE -sold_num END) AS diff
> FROM sales
> GROUP BY sale_date
> ORDER BY sale_date;
> ```

---
[[dbms-146-node-classification|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-148-query-quality-analysis|Next →]]

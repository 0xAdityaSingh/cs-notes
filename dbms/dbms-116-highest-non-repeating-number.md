---
course: DBMS
kind: practice
module: 10
module_name: "Subqueries"
order: 116
title: "Highest Non-Repeating Number"
difficulty: Basic
tags: [dbms, dbms-module-10, sql-practice]
status: todo
---
# Highest Non-Repeating Number

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Problem
> A **single number** is a number that appears exactly once in `my_numbers`. Return the **largest** single number. If there is no single number, return `NULL`.

## Tables

**my_numbers**

| column | type | notes |
|---|---|---|
| num | INT | may contain duplicates; no primary key |

## Example

**Input**

**my_numbers**

| num |
|---|
| 8 |
| 8 |
| 3 |
| 3 |
| 1 |
| 4 |
| 5 |
| 6 |

**Output**

| num |
|---|
| 6 |

## Hints

> [!tip]- Hint 1
> First find the numbers that appear exactly once with `GROUP BY num HAVING COUNT(*) = 1`.

> [!tip]- Hint 2
> Wrap that in a derived table and take `MAX(num)`. An aggregate over zero rows returns NULL, which handles the 'no single number' case for free.

## Approach

> [!note]- Approach
> The derived table lists the single numbers (1, 4, 5, 6). `MAX` over it gives 6. If every number repeated, the derived table would be empty and `MAX` would return a single row containing NULL, exactly as required.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT MAX(num) AS num
> FROM (
>     SELECT num
>     FROM my_numbers
>     GROUP BY num
>     HAVING COUNT(*) = 1
> ) AS singles;
> ```

---
[[dbms-115-all-product-buyers|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-117-find-the-first-device-logged-in-by-each-player|Next →]]

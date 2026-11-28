---
course: DBMS
kind: practice
module: 11
module_name: "Functions (Math and Conditional)"
order: 143
title: "Valid Triangle Check"
difficulty: Basic
tags: [dbms, dbms-module-11, sql-practice]
status: todo
---
# Valid Triangle Check

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Problem
> Each row of `triangle` holds three segment lengths. Report, for every row, whether the three segments **can form a triangle**.
> - Output the three lengths and a column `triangle` with `'Yes'` or `'No'`.
> - Return the result in any order.

## Tables

**triangle**

| column | type | notes |
|---|---|---|
| x | INT | positive |
| y | INT | positive |
| z | INT | positive |

`(x, y, z)` is the primary key.

## Example

**triangle**

| x | y | z |
|---|---|---|
| 13 | 15 | 30 |
| 10 | 20 | 15 |

**Output**

| x | y | z | triangle |
|---|---|---|---|
| 13 | 15 | 30 | No |
| 10 | 20 | 15 | Yes |

13 + 15 = 28 is not greater than 30, so the first row can't form a triangle.

## Hints

> [!tip]- Hint 1
> Three lengths form a triangle exactly when the **sum of any two is greater than the third**.

> [!tip]- Hint 2
> Check all three inequalities inside one `CASE WHEN ... AND ... AND ... THEN 'Yes' ELSE 'No' END`.

## Approach

> [!note]- Approach
> Use the triangle inequality: `x + y > z`, `x + z > y` and `y + z > x` must all hold. A single searched CASE returns `'Yes'` when all three are true and `'No'` otherwise.
>
> **Time:** O(n), one pass over the table.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT x, y, z,
>        CASE WHEN x + y > z AND x + z > y AND y + z > x THEN 'Yes'
>             ELSE 'No' END AS triangle
> FROM triangle;
> ```

---
[[dbms-142-advanced-case-usage|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-144-instant-food-delivery|Next →]]

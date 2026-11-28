---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 93
title: "Minimum Distance Between Points"
difficulty: Basic
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Minimum Distance Between Points

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> Table `Point` holds distinct integer positions on the X-axis. Report the **shortest distance** between any two points.

## Tables

**Point**

| column | type | notes |
|---|---|---|
| x | INT | primary key |

## Example

**Point**

| x |
|---|
| -1 |
| 0 |
| 2 |
| 7 |

**Output**

| shortest |
|---|
| 1 |

The closest pair is -1 and 0, distance 1.

## Hints

> [!tip]- Hint 1
> Pair every point with every other point using a **self join**.

> [!tip]- Hint 2
> Join with `p1.x < p2.x` so each pair appears once and the difference is always positive; then take the `MIN`.

## Approach

> [!note]- Approach
> Self-join `Point` to itself with `p1.x < p2.x`, compute `p2.x - p1.x` for every pair, and return the minimum. Sorting the points and comparing neighbours (e.g. with `LAG`) is faster for large tables, but the self join is the classic join answer.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT MIN(p2.x - p1.x) AS shortest
> FROM Point p1
> JOIN Point p2 ON p1.x < p2.x;
> ```

---
[[dbms-092-sales-analysis|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-094-suspended-accounts|Next →]]

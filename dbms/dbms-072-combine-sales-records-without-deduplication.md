---
course: DBMS
kind: practice
module: 8
module_name: "Set Operations"
order: 72
title: "Combine Sales Records Without Deduplication"
difficulty: Basic
tags: [dbms, dbms-module-8, sql-practice]
status: todo
---
# Combine Sales Records Without Deduplication

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 8: Set Operations</span>

> [!abstract] Problem
> Sales are recorded in two tables: `store_sales` (physical store) and `online_sales`. A product can be sold several times with the same quantity, and each row is a real sale.
>
> Return the **total quantity sold per product** across both channels, ordered by `product`.

## Tables

`store_sales` and `online_sales` (same structure)

| column | type | notes |
|---|---|---|
| product | VARCHAR(50) | |
| qty | INT | |

## Example

`store_sales`

| product | qty |
|---|---|
| pen | 10 |
| book | 5 |
| pen | 10 |

`online_sales`

| product | qty |
|---|---|
| pen | 10 |
| bag | 3 |

**Output**

| product | total_qty |
|---|---|
| bag | 3 |
| book | 5 |
| pen | 30 |

Three separate sales of 10 pens make 30. Using `UNION` would collapse them into one row and report 10.

## Hints

> [!tip]- Hint 1
> First combine all sale rows into one list, then aggregate.

> [!tip]- Hint 2
> Identical rows are real, separate sales here. Which set operator keeps them?

## Approach

> [!note]- Approach
> Stack both tables with `UNION ALL` inside a derived table (subquery) so every sale row survives, then `GROUP BY product` and `SUM(qty)` in the outer query. This is the classic case where `UNION` gives a silently wrong total.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT product, SUM(qty) AS total_qty
> FROM (
>     SELECT product, qty FROM store_sales
>     UNION ALL
>     SELECT product, qty FROM online_sales
> ) AS all_sales
> GROUP BY product
> ORDER BY product;
> ```

---
[[dbms-071-merge-recent-orders-from-multiple-sources|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-073-reshape-products-data|Next →]]

---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 105
title: "Product Selling Price Report"
difficulty: Basic
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Product Selling Price Report

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> Prices change over time: each `Prices` row gives a product's price for a date range. Report each product's **average selling price**, rounded to 2 decimals:
>
> `average_price = total revenue / total units sold`, where each sale is charged the price valid on its `purchase_date`.
>
> - Products with no sales report `0`.

## Tables

**Prices**

| column | type | notes |
|---|---|---|
| product_id | INT |  |
| start_date | DATE |  |
| end_date | DATE | ranges never overlap per product |
| price | INT |  |

**UnitsSold**

| column | type | notes |
|---|---|---|
| product_id | INT |  |
| purchase_date | DATE |  |
| units | INT |  |

## Example

**Prices**

| product_id | start_date | end_date | price |
|---|---|---|---|
| 1 | 2019-02-17 | 2019-02-28 | 5 |
| 1 | 2019-03-01 | 2019-03-22 | 20 |
| 2 | 2019-02-01 | 2019-02-20 | 15 |
| 2 | 2019-02-21 | 2019-03-31 | 30 |
| 3 | 2019-02-21 | 2019-03-31 | 30 |

**UnitsSold**

| product_id | purchase_date | units |
|---|---|---|
| 1 | 2019-02-25 | 100 |
| 1 | 2019-03-01 | 15 |
| 2 | 2019-02-10 | 200 |
| 2 | 2019-03-22 | 30 |

**Output**

| product_id | average_price |
|---|---|
| 1 | 6.96 |
| 2 | 16.96 |
| 3 | 0.0 |

Product 1: (100 × 5 + 15 × 20) / 115 = 6.96. Product 2: (200 × 15 + 30 × 30) / 230 = 16.96. Product 3 was never sold, so it shows 0 (`0.00` in MySQL).

## Hints

> [!tip]- Hint 1
> Match each sale to the price row that was valid on that day: the join condition needs both `product_id` and a **date range** check.

> [!tip]- Hint 2
> Start from `Prices` with a `LEFT JOIN` so product 3 (never sold) survives, and turn its `NULL` average into 0 with `IFNULL`.

## Approach

> [!note]- Approach
> `Prices LEFT JOIN UnitsSold ON same product AND purchase_date BETWEEN start_date AND end_date` attaches each sale to exactly one price period. Group by product: `SUM(price * units) / SUM(units)` is the weighted average. Wrap it in `IFNULL(..., 0)` for unsold products and `ROUND(..., 2)`.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT p.product_id,
>        ROUND(IFNULL(SUM(p.price * u.units) / SUM(u.units), 0), 2) AS average_price
> FROM Prices p
> LEFT JOIN UnitsSold u
>   ON u.product_id = p.product_id
>  AND u.purchase_date BETWEEN p.start_date AND p.end_date
> GROUP BY p.product_id;
> ```

---
[[dbms-104-a-b-buyers-without-c|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-106-updated-bank-balances|Next →]]

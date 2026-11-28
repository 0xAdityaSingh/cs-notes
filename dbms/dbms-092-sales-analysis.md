---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 92
title: "Sales Analysis"
difficulty: Basic
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Sales Analysis

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> Report the products that were sold **only** in the first quarter of 2019, i.e. between `2019-01-01` and `2019-03-31` inclusive.
> - A product with any sale outside that window doesn't qualify.
> - Products that were never sold don't qualify.

## Tables

**Product**

| column | type | notes |
|---|---|---|
| product_id | INT | primary key |
| product_name | VARCHAR(20) |  |
| unit_price | INT |  |

**Sales**

| column | type | notes |
|---|---|---|
| seller_id | INT |  |
| product_id | INT | references Product |
| buyer_id | INT |  |
| sale_date | DATE |  |
| quantity | INT |  |
| price | INT |  |

## Example

**Product**

| product_id | product_name | unit_price |
|---|---|---|
| 1 | S8 | 1000 |
| 2 | G4 | 800 |
| 3 | iPhone | 1400 |
| 4 | Pixel | 900 |

**Sales**

| seller_id | product_id | buyer_id | sale_date | quantity | price |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 2019-01-21 | 2 | 2000 |
| 1 | 2 | 2 | 2019-02-17 | 1 | 800 |
| 2 | 2 | 3 | 2019-06-02 | 1 | 800 |
| 3 | 3 | 4 | 2019-05-13 | 2 | 2800 |

**Output**

| product_id | product_name |
|---|---|
| 1 | S8 |

G4 sold in February but also in June, so it's excluded. The iPhone sold only in May, and the Pixel never sold.

## Hints

> [!tip]- Hint 1
> Filtering with `WHERE sale_date BETWEEN ...` keeps G4's February sale and wrongly includes G4. You need to look at **all** of a product's sales together.

> [!tip]- Hint 2
> Group sales by product. The product qualifies if its **earliest** sale is on or after Jan 1 and its **latest** sale is on or before Mar 31.

## Approach

> [!note]- Approach
> Join `Sales` to `Product` (the inner join also drops the never-sold Pixel), group by product, and keep groups where `MIN(sale_date) >= '2019-01-01'` and `MAX(sale_date) <= '2019-03-31'`. Checking the min and max covers every sale in the group.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT p.product_id, p.product_name
> FROM Product p
> JOIN Sales s ON s.product_id = p.product_id
> GROUP BY p.product_id, p.product_name
> HAVING MIN(s.sale_date) >= '2019-01-01'
>    AND MAX(s.sale_date) <= '2019-03-31';
> ```

---
[[dbms-091-students-enrolled-in-courses|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-093-minimum-distance-between-points|Next →]]

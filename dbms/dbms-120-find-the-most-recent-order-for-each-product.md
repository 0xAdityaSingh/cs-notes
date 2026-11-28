---
course: DBMS
kind: practice
module: 10
module_name: "Subqueries"
order: 120
title: "Find the Most Recent Order for Each Product"
difficulty: Core
tags: [dbms, dbms-module-10, sql-practice]
status: todo
---
# Find the Most Recent Order for Each Product

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Problem
> For each product, find its **most recent order(s)**. If several orders share the latest date, return all of them.
> - Products that were never ordered don't appear.
> - Order by `product_name`, then `product_id`, then `order_id`.

## Tables

**products**

| column | type | notes |
|---|---|---|
| product_id | INT | primary key |
| product_name | VARCHAR(30) |  |

**orders**

| column | type | notes |
|---|---|---|
| order_id | INT | primary key |
| order_date | DATE |  |
| customer_id | INT |  |
| product_id | INT | references products.product_id |

## Example

**Input**

**products**

| product_id | product_name |
|---|---|
| 1 | keyboard |
| 2 | mouse |
| 3 | screen |
| 4 | hard disk |

**orders**

| order_id | order_date | customer_id | product_id |
|---|---|---|---|
| 1 | 2020-07-31 | 1 | 1 |
| 2 | 2020-07-30 | 2 | 2 |
| 3 | 2020-08-29 | 3 | 3 |
| 4 | 2020-07-29 | 4 | 1 |
| 5 | 2020-06-10 | 1 | 2 |
| 6 | 2020-08-01 | 2 | 1 |
| 7 | 2020-08-01 | 3 | 3 |
| 8 | 2020-08-03 | 1 | 2 |
| 9 | 2020-08-07 | 2 | 3 |
| 10 | 2020-07-15 | 1 | 2 |
| 11 | 2020-08-01 | 3 | 1 |

**Output**

| product_name | product_id | order_id | order_date |
|---|---|---|---|
| keyboard | 1 | 6 | 2020-08-01 |
| keyboard | 1 | 11 | 2020-08-01 |
| mouse | 2 | 8 | 2020-08-03 |
| screen | 3 | 3 | 2020-08-29 |

## Hints

> [!tip]- Hint 1
> Find each product's latest order date with `MAX(order_date) ... GROUP BY product_id`.

> [!tip]- Hint 2
> Keep orders whose `(product_id, order_date)` matches; join `products` for the name and sort as required.

## Approach

> [!note]- Approach
> The subquery produces one `(product_id, latest_date)` pair per ordered product. Every order matching its product's latest date is kept, so keyboard's two orders on 2020-08-01 both appear. The hard disk has no orders, so it has no pair and doesn't appear.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT p.product_name, o.product_id, o.order_id, o.order_date
> FROM orders o
> JOIN products p ON p.product_id = o.product_id
> WHERE (o.product_id, o.order_date) IN (
>     SELECT product_id, MAX(order_date)
>     FROM orders
>     GROUP BY product_id
> )
> ORDER BY p.product_name, o.product_id, o.order_id;
> ```

---
[[dbms-119-employees-with-the-highest-salary-in-each-department|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-121-find-transactions-with-maximum-amount-per-day|Next →]]

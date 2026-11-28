---
course: DBMS
kind: practice
module: 10
module_name: "Subqueries"
order: 115
title: "All-Product Buyers"
difficulty: Core
tags: [dbms, dbms-module-10, sql-practice]
status: todo
---
# All-Product Buyers

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Problem
> Find the customers who bought **every product** listed in the `product` table.
> - `customer` may contain duplicate rows and purchases of products that aren't in `product`.
> - Return `customer_id` in any order.

## Tables

**product**

| column | type | notes |
|---|---|---|
| product_key | INT | primary key |

**customer**

| column | type | notes |
|---|---|---|
| customer_id | INT |  |
| product_key | INT | may reference a product not in product |

## Example

**Input**

**product**

| product_key |
|---|
| 5 |
| 6 |

**customer**

| customer_id | product_key |
|---|---|
| 1 | 5 |
| 2 | 6 |
| 3 | 5 |
| 3 | 6 |
| 1 | 6 |
| 1 | 6 |
| 4 | 5 |
| 5 | 5 |
| 5 | 7 |

**Output**

| customer_id |
|---|
| 1 |
| 3 |

## Hints

> [!tip]- Hint 1
> Compare the number of **distinct** products each customer bought with the total number of products.

> [!tip]- Hint 2
> Only count purchases of products that are actually in `product`; otherwise customer 5 (bought 5 and an unknown 7) would look complete.

## Approach

> [!note]- Approach
> Filter purchases to known products with `product_key IN (SELECT product_key FROM product)`, group by customer, and keep customers whose `COUNT(DISTINCT product_key)` equals `(SELECT COUNT(*) FROM product)`. This is relational division expressed with counts.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT customer_id
> FROM customer
> WHERE product_key IN (SELECT product_key FROM product)
> GROUP BY customer_id
> HAVING COUNT(DISTINCT product_key) = (SELECT COUNT(*) FROM product);
> ```

---
[[dbms-114-high-report-managers|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-116-highest-non-repeating-number|Next →]]

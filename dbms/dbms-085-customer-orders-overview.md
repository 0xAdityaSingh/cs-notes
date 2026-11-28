---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 85
title: "Customer Orders Overview"
difficulty: Basic
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Customer Orders Overview

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> For **every customer**, report their `name`, the **number of orders** they placed, and the **total amount** they spent. Customers with no orders must appear with `0` and `0`. Ignore orders whose customer doesn't exist. Order by `customer_id`.

## Tables

`customers`

| column | type | notes |
|---|---|---|
| customer_id | INT | primary key |
| name | VARCHAR(50) | |

`orders`

| column | type | notes |
|---|---|---|
| order_id | INT | primary key |
| customer_id | INT | may reference a missing customer |
| amount | INT | |

## Example

`customers`

| customer_id | name |
|---|---|
| 1 | Asha |
| 2 | Ravi |
| 3 | Meera |

`orders`

| order_id | customer_id | amount |
|---|---|---|
| 1 | 1 | 100 |
| 2 | 1 | 50 |
| 3 | 2 | 70 |
| 4 | 4 | 30 |

**Output**

| name | order_count | total_amount |
|---|---|---|
| Asha | 2 | 150 |
| Ravi | 1 | 70 |
| Meera | 0 | 0 |

## Hints

> [!tip]- Hint 1
> Start from `customers` so nobody is lost, and attach orders where they exist.

> [!tip]- Hint 2
> After the join, a customer with no orders has one row of NULL order columns. Which `COUNT` ignores NULLs, and how do you turn a NULL sum into 0?

## Approach

> [!note]- Approach
> `customers LEFT JOIN orders` keeps every customer; Meera gets one row with NULL order columns, and order 4 (customer 4) is dropped because it has no customer. Group by customer. `COUNT(o.order_id)` counts only real orders, so Meera gets 0 (whereas `COUNT(*)` would give 1). `SUM` over only NULLs is NULL, so wrap it in `COALESCE(..., 0)`.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT c.name,
>        COUNT(o.order_id)          AS order_count,
>        COALESCE(SUM(o.amount), 0) AS total_amount
> FROM customers c
> LEFT JOIN orders o ON o.customer_id = c.customer_id
> GROUP BY c.customer_id, c.name
> ORDER BY c.customer_id;
> ```

---
[[dbms-084-employees-and-their-departments|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-086-employees-with-confirmed-salary-records|Next →]]

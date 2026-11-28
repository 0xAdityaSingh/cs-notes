---
course: DBMS
kind: practice
module: 12
module_name: "CTEs and Temp Structures"
order: 163
title: "Most Frequently Ordered Product(s) for Each Customer"
difficulty: Core
tags: [dbms, dbms-module-12, sql-practice]
status: todo
---
# Most Frequently Ordered Product(s) for Each Customer

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 12: CTEs and Temp Structures</span>

> [!abstract] Problem
> Each order is for exactly one product. For **every customer**, find the product(s) they ordered **most often**. If several products tie for the highest count, return **all** of them.
>
> Return `customer_id`, `product_id` and `product_name`, in any order.

## Tables

**Orders**

| column | type | notes |
|---|---|---|
| order_id | INT | primary key |
| order_date | DATE | |
| customer_id | INT | |
| product_id | INT | references Products |

**Products**

| column | type | notes |
|---|---|---|
| product_id | INT | primary key |
| product_name | VARCHAR | |
| price | INT | |

## Example

**Products**

| product_id | product_name | price |
|---|---|---|
| 1 | Keyboard | 120 |
| 2 | Mouse | 40 |
| 3 | Monitor | 300 |
| 4 | Webcam | 90 |

**Orders**

| order_id | order_date | customer_id | product_id |
|---|---|---|---|
| 1 | 2024-01-02 | 1 | 1 |
| 2 | 2024-01-09 | 1 | 2 |
| 3 | 2024-01-15 | 1 | 2 |
| 4 | 2024-02-01 | 2 | 3 |
| 5 | 2024-02-03 | 2 | 4 |
| 6 | 2024-02-10 | 3 | 1 |
| 7 | 2024-02-12 | 3 | 1 |
| 8 | 2024-02-20 | 3 | 4 |
| 9 | 2024-03-01 | 3 | 4 |

**Output**

| customer_id | product_id | product_name |
|---|---|---|
| 1 | 2 | Mouse |
| 2 | 3 | Monitor |
| 2 | 4 | Webcam |
| 3 | 1 | Keyboard |
| 3 | 4 | Webcam |

Customer 1 bought the Mouse twice. Customer 2's two products tie at one order each, and customer 3's tie at two each, so both are returned.

## Hints

> [!tip]- Hint 1
> First count orders per (customer, product).

> [!tip]- Hint 2
> Rank those counts within each customer with `RANK()` (ties share rank 1), then keep rank 1.

## Approach

> [!note]- Approach
> 1. In a CTE, `GROUP BY customer_id, product_id` and `COUNT(*)`.
> 2. In a second CTE, `RANK() OVER (PARTITION BY customer_id ORDER BY cnt DESC)`. `RANK` (not `ROW_NUMBER`) keeps ties.
> 3. Keep rows with rank 1 and join `Products` for the name.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> WITH counts AS (
>     SELECT customer_id, product_id, COUNT(*) AS cnt
>     FROM Orders
>     GROUP BY customer_id, product_id
> ),
> ranked AS (
>     SELECT customer_id, product_id,
>            RANK() OVER (PARTITION BY customer_id ORDER BY cnt DESC) AS rnk
>     FROM counts
> )
> SELECT r.customer_id, r.product_id, p.product_name
> FROM ranked r
> JOIN Products p ON p.product_id = r.product_id
> WHERE r.rnk = 1;
> ```

---
[[dbms-162-recursive-ctes-for-hierarchies|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-164-find-missing-subtasks-for-each-task|Next →]]

---
course: DBMS
kind: practice
module: 14
module_name: "Window Functions"
order: 192
title: "Most Recent Three Orders for Each Customer"
difficulty: Core
tags: [dbms, dbms-module-14, sql-practice]
status: todo
---
# Most Recent Three Orders for Each Customer

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 14: Window Functions</span>

> [!abstract] Problem
> For each customer, return their **three most recent orders** (all of them if they have fewer than three). Output `customer_name`, `customer_id`, `order_id` and `order_date`, ordered by `customer_name`, then `customer_id`, then `order_date` descending. A customer never has two orders on the same day.

## Tables

**customers**

| column | type | notes |
|---|---|---|
| customer_id | INT | primary key |
| name | VARCHAR | |

**orders**

| column | type | notes |
|---|---|---|
| order_id | INT | primary key |
| order_date | DATE | |
| customer_id | INT | foreign key → customers |
| cost | INT | |

## Example

**Input:** customers

| customer_id | name |
|---|---|
| 1 | Winston |
| 2 | Jonathan |
| 3 | Annabelle |
| 4 | Marwan |

**orders**

| order_id | order_date | customer_id | cost |
|---|---|---|---|
| 1 | 2020-07-31 | 1 | 30 |
| 2 | 2020-07-30 | 2 | 40 |
| 3 | 2020-07-31 | 3 | 70 |
| 4 | 2020-07-29 | 4 | 100 |
| 5 | 2020-06-10 | 1 | 1010 |
| 6 | 2020-08-01 | 2 | 102 |
| 7 | 2020-08-01 | 3 | 111 |
| 8 | 2020-08-03 | 1 | 99 |
| 9 | 2020-08-07 | 2 | 32 |
| 10 | 2020-07-15 | 1 | 2 |

**Output:**

| customer_name | customer_id | order_id | order_date |
|---|---|---|---|
| Annabelle | 3 | 7 | 2020-08-01 |
| Annabelle | 3 | 3 | 2020-07-31 |
| Jonathan | 2 | 9 | 2020-08-07 |
| Jonathan | 2 | 6 | 2020-08-01 |
| Jonathan | 2 | 2 | 2020-07-30 |
| Marwan | 4 | 4 | 2020-07-29 |
| Winston | 1 | 8 | 2020-08-03 |
| Winston | 1 | 1 | 2020-07-31 |
| Winston | 1 | 10 | 2020-07-15 |

Winston's oldest order (2020-06-10) is dropped because he has four.

## Hints

> [!tip]- Hint 1
> Number each customer's orders from newest to oldest.

> [!tip]- Hint 2
> `ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC)`, then keep `rn <= 3`.

## Approach

> [!note]- Approach
> Join orders to customers, number orders per customer by `order_date DESC` with `ROW_NUMBER()`, keep the first three, and apply the required final ordering in the outer query.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> WITH ranked AS (
>     SELECT c.name AS customer_name, o.customer_id, o.order_id, o.order_date,
>            ROW_NUMBER() OVER (PARTITION BY o.customer_id ORDER BY o.order_date DESC) AS rn
>     FROM orders o
>     JOIN customers c ON c.customer_id = o.customer_id
> )
> SELECT customer_name, customer_id, order_id, order_date
> FROM ranked
> WHERE rn <= 3
> ORDER BY customer_name, customer_id, order_date DESC;
> ```

---
[[dbms-191-most-experienced-employees-in-each-project|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-193-core-relational-operations|Next →]]

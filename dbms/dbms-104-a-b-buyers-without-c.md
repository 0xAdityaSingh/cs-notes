---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 104
title: "A & B Buyers Without C"
difficulty: Core
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# A & B Buyers Without C

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> Report the customers who bought **both** product `'A'` and product `'B'` but **never** bought product `'C'`.

## Tables

**Customers**

| column | type | notes |
|---|---|---|
| customer_id | INT | primary key |
| customer_name | VARCHAR(30) |  |

**Orders**

| column | type | notes |
|---|---|---|
| order_id | INT | primary key |
| customer_id | INT | references Customers |
| product_name | VARCHAR(10) |  |

## Example

**Customers**

| customer_id | customer_name |
|---|---|
| 1 | Daniel |
| 2 | Diana |
| 3 | Elizabeth |
| 4 | Jhon |

**Orders**

| order_id | customer_id | product_name |
|---|---|---|
| 10 | 1 | A |
| 20 | 1 | B |
| 30 | 1 | D |
| 40 | 1 | C |
| 50 | 2 | A |
| 60 | 3 | A |
| 70 | 3 | B |
| 80 | 3 | D |
| 90 | 4 | C |

**Output**

| customer_id | customer_name |
|---|---|
| 3 | Elizabeth |

Daniel bought A and B but also C. Diana never bought B. Jhon bought only C.

## Hints

> [!tip]- Hint 1
> `WHERE product_name = 'A' AND product_name = 'B'` matches nothing: one row can't have two values. The check has to span a customer's **group** of orders.

> [!tip]- Hint 2
> Group orders by customer and count matches with conditional sums: `SUM(product_name = 'A') > 0`, and `SUM(product_name = 'C') = 0`.

## Approach

> [!note]- Approach
> Join `Orders` to `Customers`, group by customer, and use `HAVING` with three conditional counts. In MySQL a comparison evaluates to 1 or 0, so `SUM(product_name = 'A')` counts that customer's A orders. (Portable alternative: `SUM(CASE WHEN product_name = 'A' THEN 1 ELSE 0 END)`.)

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT c.customer_id, c.customer_name
> FROM Customers c
> JOIN Orders o ON o.customer_id = c.customer_id
> GROUP BY c.customer_id, c.customer_name
> HAVING SUM(o.product_name = 'A') > 0
>    AND SUM(o.product_name = 'B') > 0
>    AND SUM(o.product_name = 'C') = 0;
> ```

---
[[dbms-103-visitors-without-transactions|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-105-product-selling-price-report|Next →]]

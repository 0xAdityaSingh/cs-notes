---
course: DBMS
kind: practice
module: 7
module_name: "Aggregation and Analysis"
order: 61
title: "Highest Order Placing Customer"
difficulty: Basic
tags: [dbms, dbms-module-7, sql-practice]
status: todo
---
# Highest Order Placing Customer

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 7: Aggregation and Analysis</span>

> [!abstract] Problem
> Return the `customer_number` of the customer who placed the **most orders**. If several customers tie for the most, return **all** of them, in any order.

## Tables

**Orders**

| column | type | notes |
|---|---|---|
| order_number | INT | primary key |
| customer_number | INT | |

## Example

**Input**

**Orders**

| order_number | customer_number |
|---|---|
| 1 | 1 |
| 2 | 2 |
| 3 | 3 |
| 4 | 3 |
| 5 | 2 |
| 6 | 4 |

**Output**

| customer_number |
|---|
| 2 |
| 3 |

Customers 2 and 3 both placed 2 orders, more than anyone else.

## Hints

> [!tip]- Hint 1
> `ORDER BY COUNT(*) DESC LIMIT 1` returns only one customer even when there's a tie.

> [!tip]- Hint 2
> First find the maximum order count, then keep every group that reaches it.

## Approach

> [!note]- Approach
> Count orders per customer, and keep groups whose count equals the largest count. The largest count comes from a subquery over the per-customer counts. (In MySQL 8 a window function, `RANK() OVER (ORDER BY COUNT(*) DESC)`, works too.)

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT customer_number
> FROM Orders
> GROUP BY customer_number
> HAVING COUNT(*) = (
>     SELECT MAX(cnt)
>     FROM (SELECT COUNT(*) AS cnt FROM Orders GROUP BY customer_number) AS per_customer
> );
> ```

---
[[dbms-060-crm-automotive-sales-analysis|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-062-frequent-actor-director-duos|Next →]]

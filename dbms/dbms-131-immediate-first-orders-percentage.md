---
course: DBMS
kind: practice
module: 10
module_name: "Subqueries"
order: 131
title: "Immediate First Orders Percentage"
difficulty: Core
tags: [dbms, dbms-module-10, sql-practice]
status: todo
---
# Immediate First Orders Percentage

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Problem
> An order is **immediate** if `order_date` equals the customer's preferred delivery date, and **scheduled** otherwise. Each customer's **first order** is their order with the earliest `order_date`. Find the percentage of customers whose first order is immediate, rounded to **2 decimal places**.

## Tables

**delivery**

| column | type | notes |
|---|---|---|
| delivery_id | INT | primary key |
| customer_id | INT |  |
| order_date | DATE |  |
| customer_pref_delivery_date | DATE | on or after order_date |

## Example

**Input**

**delivery**

| delivery_id | customer_id | order_date | customer_pref_delivery_date |
|---|---|---|---|
| 1 | 1 | 2019-08-01 | 2019-08-02 |
| 2 | 2 | 2019-08-02 | 2019-08-02 |
| 3 | 1 | 2019-08-11 | 2019-08-12 |
| 4 | 3 | 2019-08-24 | 2019-08-24 |
| 5 | 3 | 2019-08-21 | 2019-08-22 |
| 6 | 2 | 2019-08-11 | 2019-08-13 |
| 7 | 4 | 2019-08-09 | 2019-08-09 |

**Output**

| immediate_percentage |
|---|
| 50.0 |

## Hints

> [!tip]- Hint 1
> Restrict to first orders with `(customer_id, order_date) IN (SELECT customer_id, MIN(order_date) ... GROUP BY customer_id)`.

> [!tip]- Hint 2
> In MySQL a comparison evaluates to 1 or 0, so `AVG(order_date = customer_pref_delivery_date)` is directly the fraction of immediate orders.

## Approach

> [!note]- Approach
> The subquery identifies each customer's first order (customers 1, 2, 3, 4 → deliveries 1, 2, 5, 7). Two of those four are immediate. `AVG` of the boolean comparison gives 0.5, so the result is 50.00.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT ROUND(AVG(order_date = customer_pref_delivery_date) * 100, 2) AS immediate_percentage
> FROM delivery
> WHERE (customer_id, order_date) IN (
>     SELECT customer_id, MIN(order_date)
>     FROM delivery
>     GROUP BY customer_id
> );
> ```

---
[[dbms-130-boolean-expression-evaluator|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-132-find-all-employees-reporting-to-the-head-of-the-company|Next →]]

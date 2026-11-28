---
course: DBMS
kind: practice
module: 10
module_name: "Subqueries"
order: 129
title: "Order Count per Customer"
difficulty: Basic
tags: [dbms, dbms-module-10, sql-practice]
status: todo
---
# Order Count per Customer

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Problem
> For **every** customer, report how many orders they placed, including customers with zero orders.
> - Orders with a `NULL` customer are ignored.
> - Order by `customer_id`.

## Tables

**customers**

| column | type | notes |
|---|---|---|
| customer_id | INT | primary key |
| name | VARCHAR(30) |  |

**orders**

| column | type | notes |
|---|---|---|
| order_id | INT | primary key |
| customer_id | INT | references customers.customer_id; may be NULL |

## Example

**Input**

**customers**

| customer_id | name |
|---|---|
| 1 | Ana |
| 2 | Ben |
| 3 | Cy |

**orders**

| order_id | customer_id |
|---|---|
| 101 | 1 |
| 102 | 1 |
| 103 | 3 |
| 104 | NULL |

**Output**

| customer_id | name | order_count |
|---|---|---|
| 1 | Ana | 2 |
| 2 | Ben | 0 |
| 3 | Cy | 1 |

## Hints

> [!tip]- Hint 1
> Start from `customers` so nobody is lost, even customers without orders.

> [!tip]- Hint 2
> A correlated scalar subquery `(SELECT COUNT(*) FROM orders o WHERE o.customer_id = c.customer_id)` returns 0 when there are no matches.

## Approach

> [!note]- Approach
> `COUNT(*)` over an empty set is 0, not NULL, so the correlated subquery naturally reports zero for Ben. The order with a NULL customer never equals any `customer_id`, so it isn't counted. The equivalent join version is `LEFT JOIN orders ... GROUP BY` with `COUNT(o.order_id)`.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT c.customer_id,
>        c.name,
>        (SELECT COUNT(*) FROM orders o WHERE o.customer_id = c.customer_id) AS order_count
> FROM customers c
> ORDER BY c.customer_id;
> ```

---
[[dbms-128-football-team-scores|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-130-boolean-expression-evaluator|Next →]]

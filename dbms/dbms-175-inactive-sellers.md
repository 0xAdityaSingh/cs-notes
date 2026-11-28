---
course: DBMS
kind: practice
module: 13
module_name: "Dates and Time"
order: 175
title: "Inactive Sellers"
difficulty: Basic
tags: [dbms, dbms-module-13, sql-practice]
status: todo
---
# Inactive Sellers

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 13: Dates and Time</span>

> [!abstract] Problem
> Find the names of all sellers who made **no sales in 2020**. Sellers with no orders at all also count as inactive.
>
> Return `seller_name`, ordered alphabetically.

## Tables

**Orders**

| column | type | notes |
|---|---|---|
| order_id | INT | primary key |
| sale_date | DATE | |
| order_cost | INT | |
| customer_id | INT | |
| seller_id | INT | references Seller |

**Seller**

| column | type | notes |
|---|---|---|
| seller_id | INT | primary key |
| seller_name | VARCHAR | |

## Example

**Seller**

| seller_id | seller_name |
|---|---|
| 1 | Meera |
| 2 | Rohan |
| 3 | Tara |
| 4 | Arjun |

**Orders**

| order_id | sale_date | order_cost | customer_id | seller_id |
|---|---|---|---|---|
| 1 | 2020-03-01 | 1500 | 101 | 1 |
| 2 | 2020-05-25 | 2400 | 102 | 2 |
| 3 | 2019-05-25 | 800 | 101 | 3 |
| 4 | 2020-09-13 | 1000 | 103 | 2 |
| 5 | 2019-02-11 | 700 | 101 | 4 |

**Output**

| seller_name |
|---|
| Arjun |
| Tara |

Meera and Rohan sold in 2020; Tara and Arjun only sold in 2019.

## Hints

> [!tip]- Hint 1
> This is an anti-join: sellers for whom **no** 2020 order exists.

> [!tip]- Hint 2
> Put the 2020 date condition **inside** the `NOT EXISTS` subquery (or the `LEFT JOIN ... ON`), not in the outer `WHERE`.

## Approach

> [!note]- Approach
> For each seller, check `NOT EXISTS` an order by that seller with `sale_date >= '2020-01-01' AND sale_date < '2021-01-01'`. Sellers with only older orders, or no orders, pass. Order by name.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT s.seller_name
> FROM Seller s
> WHERE NOT EXISTS (
>     SELECT 1
>     FROM Orders o
>     WHERE o.seller_id = s.seller_id
>       AND o.sale_date >= '2020-01-01'
>       AND o.sale_date <  '2021-01-01'
> )
> ORDER BY s.seller_name;
> ```

---
[[dbms-174-restaurant-payment-trends|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-176-everything-about-window-functions|Next →]]

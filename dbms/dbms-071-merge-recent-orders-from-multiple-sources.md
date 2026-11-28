---
course: DBMS
kind: practice
module: 8
module_name: "Set Operations"
order: 71
title: "Merge Recent Orders from Multiple Sources"
difficulty: Basic
tags: [dbms, dbms-module-8, sql-practice]
status: todo
---
# Merge Recent Orders from Multiple Sources

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 8: Set Operations</span>

> [!abstract] Problem
> Orders arrive from the website (`web_orders`) and the mobile app (`app_orders`). Order ids never clash between the two.
>
> Return all orders placed **on or after 2024-03-01** from both sources, with a `source` column (`'web'` or `'app'`). Sort by `order_date` (newest first), then `order_id`.

## Tables

`web_orders` and `app_orders` (same structure)

| column | type | notes |
|---|---|---|
| order_id | INT | primary key |
| customer_id | INT | |
| amount | DECIMAL(10,2) | |
| order_date | DATE | |

## Example

`web_orders`

| order_id | customer_id | amount | order_date |
|---|---|---|---|
| 101 | 1 | 250.00 | 2024-02-20 |
| 102 | 2 | 99.50 | 2024-03-02 |
| 103 | 1 | 40.00 | 2024-03-05 |

`app_orders`

| order_id | customer_id | amount | order_date |
|---|---|---|---|
| 201 | 3 | 120.00 | 2024-03-01 |
| 202 | 2 | 75.25 | 2024-02-28 |
| 203 | 4 | 310.00 | 2024-03-05 |

**Output**

| order_id | customer_id | amount | order_date | source |
|---|---|---|---|---|
| 103 | 1 | 40.00 | 2024-03-05 | web |
| 203 | 4 | 310.00 | 2024-03-05 | app |
| 102 | 2 | 99.50 | 2024-03-02 | web |
| 201 | 3 | 120.00 | 2024-03-01 | app |

## Hints

> [!tip]- Hint 1
> Filter each table separately, then stack the results. Add the source as a literal column in each `SELECT`.

> [!tip]- Hint 2
> The sources are disjoint, so there's nothing to de-duplicate. Which operator skips that work?

## Approach

> [!note]- Approach
> Write one `SELECT` per source, each with its own `WHERE order_date >= '2024-03-01'` and a constant `source` column. Combine with `UNION ALL`: order ids never clash, so de-duplication would be wasted work. A single `ORDER BY` at the end sorts the merged list.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT order_id, customer_id, amount, order_date, 'web' AS source
> FROM web_orders
> WHERE order_date >= '2024-03-01'
> UNION ALL
> SELECT order_id, customer_id, amount, order_date, 'app' AS source
> FROM app_orders
> WHERE order_date >= '2024-03-01'
> ORDER BY order_date DESC, order_id;
> ```

---
[[dbms-070-combine-active-and-archived-users|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-072-combine-sales-records-without-deduplication|Next →]]

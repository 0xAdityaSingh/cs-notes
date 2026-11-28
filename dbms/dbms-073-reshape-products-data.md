---
course: DBMS
kind: practice
module: 8
module_name: "Set Operations"
order: 73
title: "Reshape Products Data"
difficulty: Basic
tags: [dbms, dbms-module-8, sql-practice]
status: todo
---
# Reshape Products Data

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 8: Set Operations</span>

> [!abstract] Problem
> The `products` table stores one row per product with a price column for each store (`store1`, `store2`, `store3`). A `NULL` price means the product isn't sold in that store.
>
> Reshape it into one row per **(product_id, store, price)**, leaving out stores where the product isn't sold. Any row order is fine.

## Tables

`products`

| column | type | notes |
|---|---|---|
| product_id | INT | primary key |
| store1 | INT | price, NULL if not sold |
| store2 | INT | price, NULL if not sold |
| store3 | INT | price, NULL if not sold |

## Example

`products`

| product_id | store1 | store2 | store3 |
|---|---|---|---|
| 0 | 95 | 100 | 105 |
| 1 | 70 | NULL | 80 |

**Output**

| product_id | store | price |
|---|---|---|
| 0 | store1 | 95 |
| 0 | store2 | 100 |
| 0 | store3 | 105 |
| 1 | store1 | 70 |
| 1 | store3 | 80 |

## Hints

> [!tip]- Hint 1
> Each output row comes from one column of the input. Can you write one `SELECT` per store column?

> [!tip]- Hint 2
> Label each `SELECT` with a constant store name, filter out NULL prices, and stack the results.

## Approach

> [!note]- Approach
> This is an **unpivot**: columns become rows. Write one `SELECT product_id, 'storeN' AS store, storeN AS price ... WHERE storeN IS NOT NULL` per column and combine them with `UNION ALL`. The branches can't produce duplicate rows (each has a different store label), so `UNION ALL` is both correct and cheaper.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT product_id, 'store1' AS store, store1 AS price FROM products WHERE store1 IS NOT NULL
> UNION ALL
> SELECT product_id, 'store2', store2 FROM products WHERE store2 IS NOT NULL
> UNION ALL
> SELECT product_id, 'store3', store3 FROM products WHERE store3 IS NOT NULL;
> ```

---
[[dbms-072-combine-sales-records-without-deduplication|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-074-joins-deep-dive|Next →]]

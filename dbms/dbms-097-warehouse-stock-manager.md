---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 97
title: "Warehouse Stock Manager"
difficulty: Basic
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Warehouse Stock Manager

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> Each warehouse stores units of several products, and each product has a width, length and height. Report the **total volume** of stock in each warehouse: the sum of `units × width × length × height` over its products.

## Tables

**Warehouse**

| column | type | notes |
|---|---|---|
| name | VARCHAR(20) | warehouse name |
| product_id | INT | references Products |
| units | INT |  |

**Products**

| column | type | notes |
|---|---|---|
| product_id | INT | primary key |
| product_name | VARCHAR(20) |  |
| Width | INT |  |
| Length | INT |  |
| Height | INT |  |

## Example

**Warehouse**

| name | product_id | units |
|---|---|---|
| LCHouse1 | 1 | 1 |
| LCHouse1 | 2 | 10 |
| LCHouse1 | 3 | 5 |
| LCHouse2 | 1 | 2 |
| LCHouse2 | 2 | 2 |
| LCHouse3 | 4 | 1 |

**Products**

| product_id | product_name | Width | Length | Height |
|---|---|---|---|---|
| 1 | LC-TV | 5 | 50 | 40 |
| 2 | LC-KeyChain | 5 | 5 | 5 |
| 3 | LC-Phone | 2 | 10 | 10 |
| 4 | LC-T-Shirt | 4 | 10 | 20 |

**Output**

| warehouse_name | volume |
|---|---|
| LCHouse1 | 12250 |
| LCHouse2 | 20250 |
| LCHouse3 | 800 |

LCHouse1 = 1 × 10000 + 10 × 125 + 5 × 200 = 12250. LCHouse2 = 2 × 10000 + 2 × 125 = 20250. LCHouse3 = 1 × 800.

## Hints

> [!tip]- Hint 1
> Each warehouse row needs its product's dimensions, so start with a join.

> [!tip]- Hint 2
> Multiply `units` by the product's volume inside `SUM`, grouped by warehouse.

## Approach

> [!note]- Approach
> Join `Warehouse` to `Products` on `product_id`, compute `units * Width * Length * Height` per row, and sum per warehouse name.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT w.name AS warehouse_name,
>        SUM(w.units * p.Width * p.Length * p.Height) AS volume
> FROM Warehouse w
> JOIN Products p ON p.product_id = w.product_id
> GROUP BY w.name;
> ```

---
[[dbms-096-average-experience-by-project|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-098-table-join-operation|Next →]]

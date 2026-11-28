---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 98
title: "Table Join Operation"
difficulty: Basic
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Table Join Operation

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> List **every order** with the name and city of the customer who placed it, ordered by `order_id`.
> - If the order's customer isn't in `Customers`, show `NULL` for both name and city; don't drop the order.

## Tables

**Customers**

| column | type | notes |
|---|---|---|
| customer_id | INT | primary key |
| name | VARCHAR(30) |  |
| city | VARCHAR(30) | nullable |

**Orders**

| column | type | notes |
|---|---|---|
| order_id | INT | primary key |
| customer_id | INT | references Customers (not enforced) |
| amount | INT |  |

## Example

**Customers**

| customer_id | name | city |
|---|---|---|
| 1 | Ravi | Pune |
| 2 | Meera | Delhi |
| 3 | Sam | NULL |

**Orders**

| order_id | customer_id | amount |
|---|---|---|
| 101 | 1 | 250 |
| 102 | 2 | 400 |
| 103 | 1 | 120 |
| 104 | 5 | 90 |
| 105 | 3 | 60 |

**Output**

| order_id | name | city |
|---|---|---|
| 101 | Ravi | Pune |
| 102 | Meera | Delhi |
| 103 | Ravi | Pune |
| 104 | NULL | NULL |
| 105 | Sam | NULL |

## Hints

> [!tip]- Hint 1
> Which table must keep **all** its rows? That table goes on the left.

> [!tip]- Hint 2
> An `INNER JOIN` would silently drop order 104. Use a `LEFT JOIN` from `Orders` to `Customers`.

## Approach

> [!note]- Approach
> `Orders LEFT JOIN Customers` keeps every order and fills customer columns with `NULL` when there's no match. Note the two different kinds of `NULL` in the output: order 104 has no customer at all, while Sam exists but has no city.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT o.order_id, c.name, c.city
> FROM Orders o
> LEFT JOIN Customers c ON c.customer_id = o.customer_id
> ORDER BY o.order_id;
> ```

---
[[dbms-097-warehouse-stock-manager|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-099-inactive-customers|Next →]]

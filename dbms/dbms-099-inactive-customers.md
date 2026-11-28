---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 99
title: "Inactive Customers"
difficulty: Basic
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Inactive Customers

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> Report the names of customers who have **never placed an order**.
> - `Orders.customer_id` may contain `NULL` (e.g. guest checkouts).

## Tables

**Customers**

| column | type | notes |
|---|---|---|
| id | INT | primary key |
| name | VARCHAR(30) |  |

**Orders**

| column | type | notes |
|---|---|---|
| id | INT | primary key |
| customerId | INT | references Customers, nullable |

## Example

**Customers**

| id | name |
|---|---|
| 1 | Joe |
| 2 | Henry |
| 3 | Sam |
| 4 | Max |

**Orders**

| id | customerId |
|---|---|
| 1 | 3 |
| 2 | 1 |
| 3 | NULL |

**Output**

| Customers |
|---|
| Henry |
| Max |

Joe and Sam have orders. The guest order with a `NULL` customer doesn't belong to anyone, and with the anti-join it doesn't hide Henry and Max.

## Hints

> [!tip]- Hint 1
> `WHERE id NOT IN (SELECT customerId FROM Orders)` returns **nothing** here: comparing with the `NULL` in the list makes every `NOT IN` test unknown.

> [!tip]- Hint 2
> Use an **anti-join**: `LEFT JOIN` orders and keep customers where the order side is `NULL` (or use `NOT EXISTS`).

## Approach

> [!note]- Approach
> `Customers LEFT JOIN Orders` gives every customer, with `NULL` order columns for customers with no orders. Filter `WHERE o.id IS NULL`. Unlike `NOT IN`, this is unaffected by `NULL` values in `Orders.customerId`.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT c.name AS Customers
> FROM Customers c
> LEFT JOIN Orders o ON o.customerId = c.id
> WHERE o.id IS NULL;
> ```

---
[[dbms-098-table-join-operation|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-100-students-enrolled-in-non-existent-departments|Next →]]

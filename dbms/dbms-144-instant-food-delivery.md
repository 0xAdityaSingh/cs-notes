---
course: DBMS
kind: practice
module: 11
module_name: "Functions (Math and Conditional)"
order: 144
title: "Instant Food Delivery"
difficulty: Basic
tags: [dbms, dbms-module-11, sql-practice]
status: todo
---
# Instant Food Delivery

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Problem
> A customer's order is **immediate** if the order date equals the customer's preferred delivery date; otherwise it's **scheduled**. Find the **percentage of immediate orders** in the table, rounded to 2 decimal places.

## Tables

**delivery**

| column | type | notes |
|---|---|---|
| delivery_id | INT | primary key |
| customer_id | INT | |
| order_date | DATE | |
| customer_pref_delivery_date | DATE | on or after `order_date` |

## Example

**delivery**

| delivery_id | customer_id | order_date | customer_pref_delivery_date |
|---|---|---|---|
| 1 | 1 | 2019-08-01 | 2019-08-02 |
| 2 | 5 | 2019-08-02 | 2019-08-02 |
| 3 | 1 | 2019-08-11 | 2019-08-11 |
| 4 | 3 | 2019-08-24 | 2019-08-26 |
| 5 | 4 | 2019-08-21 | 2019-08-22 |
| 6 | 2 | 2019-08-11 | 2019-08-13 |

**Output**

| immediate_percentage |
|---|
| 33.33 |

Orders 2 and 3 are immediate: 2 out of 6 = 33.33%.

## Hints

> [!tip]- Hint 1
> Turn each row into 1 (immediate) or 0 (scheduled) with a CASE.

> [!tip]- Hint 2
> The percentage is `100 * (sum of those 1s) / (number of rows)`, then ROUND to 2 places. Multiply by `100.0` to avoid integer division in some databases.

## Approach

> [!note]- Approach
> `CASE WHEN order_date = customer_pref_delivery_date THEN 1 ELSE 0 END` flags immediate orders. Summing the flags counts them; dividing by `COUNT(*)` and multiplying by 100 gives the percentage.
>
> **Time:** O(n), one scan.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT ROUND(100.0 * SUM(CASE WHEN order_date = customer_pref_delivery_date THEN 1 ELSE 0 END)
>              / COUNT(*), 2) AS immediate_percentage
> FROM delivery;
> ```

---
[[dbms-143-valid-triangle-check|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-145-special-bonus-calculation|Next →]]

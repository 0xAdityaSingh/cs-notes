---
course: DBMS
kind: practice
module: 6
module_name: "Querying Essentials"
order: 41
title: "Profitable Customers in 2021"
difficulty: Basic
tags: [dbms, dbms-module-6, sql-practice]
status: todo
---
# Profitable Customers in 2021

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 6: Querying Essentials</span>

> [!abstract] Problem
> Each row of `Customers` is one customer's revenue for one year (`(customer_id, year)` is unique).
>
> Return the `customer_id` of every customer with **positive revenue in 2021**, in any order.

## Tables

**Customers**

| column | type | notes |
|---|---|---|
| customer_id | INT | |
| year | INT | (customer_id, year) is the primary key |
| revenue | INT | can be negative or zero |

## Example

**Input**

**Customers**

| customer_id | year | revenue |
|---|---|---|
| 1 | 2018 | 50 |
| 1 | 2021 | 30 |
| 1 | 2020 | 70 |
| 2 | 2021 | -50 |
| 3 | 2018 | 10 |
| 3 | 2016 | 50 |
| 4 | 2021 | 20 |
| 5 | 2021 | 0 |

**Output**

| customer_id |
|---|
| 1 |
| 4 |

Customer 2 lost money in 2021, customer 5 broke even (0 is not positive), and customer 3 has no 2021 row.

## Hints

> [!tip]- Hint 1
> Two conditions on the same row: the year and the revenue.

> [!tip]- Hint 2
> "Positive" means strictly greater than zero.

## Approach

> [!note]- Approach
> Because each customer has at most one row per year, no grouping is needed: keep rows where `year = 2021 AND revenue > 0` and return their ids.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT customer_id
> FROM Customers
> WHERE year = 2021
>   AND revenue > 0;
> ```

---
[[dbms-040-big-countries|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-042-odd-non-boring-movies|Next →]]

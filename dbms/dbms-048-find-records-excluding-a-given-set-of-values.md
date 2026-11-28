---
course: DBMS
kind: practice
module: 6
module_name: "Querying Essentials"
order: 48
title: "Find Records Excluding a Given Set of Values"
difficulty: Basic
tags: [dbms, dbms-module-6, sql-practice]
status: todo
---
# Find Records Excluding a Given Set of Values

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 6: Querying Essentials</span>

> [!abstract] Problem
> Return the `order_id` and `status` of every order that is **neither cancelled nor refunded**.
>
> Orders with a NULL status haven't been processed yet; they're still active and **must be included**.

## Tables

**Orders**

| column | type | notes |
|---|---|---|
| order_id | INT | primary key |
| customer_id | INT | |
| status | VARCHAR | NULL = not processed yet |

## Example

**Input**

**Orders**

| order_id | customer_id | status |
|---|---|---|
| 1 | 10 | delivered |
| 2 | 11 | cancelled |
| 3 | 10 | shipped |
| 4 | 12 | refunded |
| 5 | 13 | NULL |
| 6 | 11 | delivered |

**Output**

| order_id | status |
|---|---|
| 1 | delivered |
| 3 | shipped |
| 5 | NULL |
| 6 | delivered |

## Hints

> [!tip]- Hint 1
> `NOT IN ('cancelled', 'refunded')` handles the two excluded values.

> [!tip]- Hint 2
> What does `NULL NOT IN (...)` evaluate to? Order 5 must still appear.

## Approach

> [!note]- Approach
> `status NOT IN ('cancelled', 'refunded')` is UNKNOWN when status is NULL, so order 5 would be dropped. Add `OR status IS NULL` to keep it.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT order_id, status
> FROM Orders
> WHERE status NOT IN ('cancelled', 'refunded')
>    OR status IS NULL;
> ```

---
[[dbms-047-filter-records-excluding-a-specific-pattern|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-049-find-salaries-outside-the-expected-range|Next →]]

---
course: DBMS
kind: practice
module: 10
module_name: "Subqueries"
order: 118
title: "Salespersons Without RED Orders"
difficulty: Basic
tags: [dbms, dbms-module-10, sql-practice]
status: todo
---
# Salespersons Without RED Orders

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Problem
> Find the names of all salespersons who did **not** make any order for the company named **RED**.

## Tables

**sales_person**

| column | type | notes |
|---|---|---|
| sales_id | INT | primary key |
| name | VARCHAR(30) |  |

**company**

| column | type | notes |
|---|---|---|
| com_id | INT | primary key |
| name | VARCHAR(30) |  |

**orders**

| column | type | notes |
|---|---|---|
| order_id | INT | primary key |
| com_id | INT | references company.com_id |
| sales_id | INT | references sales_person.sales_id |

## Example

**Input**

**sales_person**

| sales_id | name |
|---|---|
| 1 | John |
| 2 | Amy |
| 3 | Mark |
| 4 | Pam |
| 5 | Alex |

**company**

| com_id | name |
|---|---|
| 1 | RED |
| 2 | ORANGE |
| 3 | YELLOW |
| 4 | GREEN |

**orders**

| order_id | com_id | sales_id |
|---|---|---|
| 1 | 3 | 4 |
| 2 | 4 | 5 |
| 3 | 1 | 1 |
| 4 | 1 | 4 |

**Output**

| name |
|---|
| Amy |
| Mark |
| Alex |

## Hints

> [!tip]- Hint 1
> First find the `sales_id`s that **did** sell to RED.

> [!tip]- Hint 2
> Then return every salesperson whose id is not in that list (salespersons with no orders at all also qualify).

## Approach

> [!note]- Approach
> The inner query joins `orders` to `company` and keeps RED's orders, yielding sales ids 1 (John) and 4 (Pam). `NOT IN` returns everyone else, including Amy and Mark, who have no orders at all. `sales_id` is never NULL here, so `NOT IN` is safe; `NOT EXISTS` would also work.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT name
> FROM sales_person
> WHERE sales_id NOT IN (
>     SELECT o.sales_id
>     FROM orders o
>     JOIN company c ON c.com_id = o.com_id
>     WHERE c.name = 'RED'
> );
> ```

---
[[dbms-117-find-the-first-device-logged-in-by-each-player|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-119-employees-with-the-highest-salary-in-each-department|Next →]]

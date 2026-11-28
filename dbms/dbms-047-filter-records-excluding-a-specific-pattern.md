---
course: DBMS
kind: practice
module: 6
module_name: "Querying Essentials"
order: 47
title: "Filter Records Excluding a Specific Pattern"
difficulty: Basic
tags: [dbms, dbms-module-6, sql-practice]
status: todo
---
# Filter Records Excluding a Specific Pattern

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 6: Querying Essentials</span>

> [!abstract] Problem
> The catalogue is polluted with internal test items. Return every product whose name does **not contain the text `test` anywhere**, ignoring case, in any order.

## Tables

**Products**

| column | type | notes |
|---|---|---|
| product_id | INT | primary key |
| product_name | VARCHAR | never NULL |

## Example

**Input**

**Products**

| product_id | product_name |
|---|---|
| 1 | Laptop |
| 2 | Test Kit |
| 3 | Monitor |
| 4 | Protest Banner |
| 5 | Mouse |
| 6 | Contest Prize |

**Output**

| product_id | product_name |
|---|---|
| 1 | Laptop |
| 3 | Monitor |
| 5 | Mouse |

"Pro**test** Banner" and "Con**test** Prize" contain the text too, so they're excluded.

## Hints

> [!tip]- Hint 1
> "Anywhere in the name" means wildcards on both sides of the word.

> [!tip]- Hint 2
> MySQL's default collation makes `LIKE` case-insensitive, so one pattern covers `Test` and `test`.

## Approach

> [!note]- Approach
> `WHERE product_name NOT LIKE '%test%'`. Under a case-sensitive collation you'd write `LOWER(product_name) NOT LIKE '%test%'` instead.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT product_id, product_name
> FROM Products
> WHERE product_name NOT LIKE '%test%';
> ```

---
[[dbms-046-like-and-not-like|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-048-find-records-excluding-a-given-set-of-values|Next →]]

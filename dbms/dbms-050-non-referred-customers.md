---
course: DBMS
kind: practice
module: 6
module_name: "Querying Essentials"
order: 50
title: "Non-Referred Customers"
difficulty: Basic
tags: [dbms, dbms-module-6, sql-practice]
status: todo
---
# Non-Referred Customers

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 6: Querying Essentials</span>

> [!abstract] Problem
> Each customer may have been referred by another customer (`referee_id`). Return the names of customers who were **not referred by the customer with id 2**, including customers who weren't referred by anyone.

## Tables

**Customer**

| column | type | notes |
|---|---|---|
| id | INT | primary key |
| name | VARCHAR | |
| referee_id | INT | id of the referring customer, NULL if none |

## Example

**Input**

**Customer**

| id | name | referee_id |
|---|---|---|
| 1 | Will | NULL |
| 2 | Jane | NULL |
| 3 | Alex | 2 |
| 4 | Bill | NULL |
| 5 | Zack | 1 |
| 6 | Mark | 2 |

**Output**

| name |
|---|
| Will |
| Jane |
| Bill |
| Zack |

## Hints

> [!tip]- Hint 1
> `referee_id <> 2` looks right. Try it on Will's row.

> [!tip]- Hint 2
> Rows with a NULL referee need their own condition.

## Approach

> [!note]- Approach
> `referee_id <> 2` is UNKNOWN for NULL, so un-referred customers vanish. Combine it with `OR referee_id IS NULL` (or use `COALESCE(referee_id, 0) <> 2`).

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT name
> FROM Customer
> WHERE referee_id <> 2
>    OR referee_id IS NULL;
> ```

---
[[dbms-049-find-salaries-outside-the-expected-range|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-051-data-summarization|Next →]]

---
course: DBMS
kind: practice
module: 6
module_name: "Querying Essentials"
order: 42
title: "Odd Non-Boring Movies"
difficulty: Basic
tags: [dbms, dbms-module-6, sql-practice]
status: todo
---
# Odd Non-Boring Movies

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 6: Querying Essentials</span>

> [!abstract] Problem
> Return the movies with an **odd `id`** whose description is **not `'boring'`**, ordered by `rating` from highest to lowest.

## Tables

**Cinema**

| column | type | notes |
|---|---|---|
| id | INT | primary key |
| movie | VARCHAR | |
| description | VARCHAR | never NULL |
| rating | DECIMAL(2,1) | 0.0 to 10.0 |

## Example

**Input**

**Cinema**

| id | movie | description | rating |
|---|---|---|---|
| 1 | War | great 3D | 8.9 |
| 2 | Science | fiction | 8.5 |
| 3 | Irish | boring | 6.2 |
| 4 | Ice song | Fantasy | 8.6 |
| 5 | House card | Interesting | 9.1 |
| 7 | Quiet Place | boring | 7 |

**Output**

| id | movie | description | rating |
|---|---|---|---|
| 5 | House card | Interesting | 9.1 |
| 1 | War | great 3D | 8.9 |

## Hints

> [!tip]- Hint 1
> An odd number leaves remainder 1 when divided by 2.

> [!tip]- Hint 2
> Filter first, then sort the survivors with `ORDER BY ... DESC`.

## Approach

> [!note]- Approach
> Use `id % 2 = 1` (or `MOD(id, 2) = 1`) for odd ids, `description <> 'boring'` for the second condition, then `ORDER BY rating DESC`.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT id, movie, description, rating
> FROM Cinema
> WHERE id % 2 = 1
>   AND description <> 'boring'
> ORDER BY rating DESC;
> ```

---
[[dbms-041-profitable-customers-in-2021|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-043-filtering-essentials|Next →]]

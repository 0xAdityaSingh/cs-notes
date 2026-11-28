---
course: DBMS
kind: practice
module: 7
module_name: "Aggregation and Analysis"
order: 62
title: "Frequent Actor-Director Duos"
difficulty: Basic
tags: [dbms, dbms-module-7, sql-practice]
status: todo
---
# Frequent Actor-Director Duos

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 7: Aggregation and Analysis</span>

> [!abstract] Problem
> Each row is one film an actor made with a director (`ts` is a unique id for the collaboration). Return every `(actor_id, director_id)` pair that worked together **at least three times**, in any order.

## Tables

**ActorDirector**

| column | type | notes |
|---|---|---|
| actor_id | INT | |
| director_id | INT | |
| ts | INT | primary key |

## Example

**Input**

**ActorDirector**

| actor_id | director_id | ts |
|---|---|---|
| 1 | 1 | 0 |
| 1 | 1 | 1 |
| 1 | 1 | 2 |
| 1 | 2 | 3 |
| 1 | 2 | 4 |
| 2 | 1 | 5 |
| 2 | 1 | 6 |
| 2 | 1 | 7 |
| 2 | 2 | 8 |

**Output**

| actor_id | director_id |
|---|---|
| 1 | 1 |
| 2 | 1 |

## Hints

> [!tip]- Hint 1
> Group by the pair, not by actor or director alone.

> [!tip]- Hint 2
> A condition on the count of a group belongs in `HAVING`.

## Approach

> [!note]- Approach
> `GROUP BY actor_id, director_id HAVING COUNT(*) >= 3`.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT actor_id, director_id
> FROM ActorDirector
> GROUP BY actor_id, director_id
> HAVING COUNT(*) >= 3;
> ```

---
[[dbms-061-highest-order-placing-customer|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-063-large-classes|Next →]]

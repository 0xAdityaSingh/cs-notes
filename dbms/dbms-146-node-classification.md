---
course: DBMS
kind: practice
module: 11
module_name: "Functions (Math and Conditional)"
order: 146
title: "Node Classification"
difficulty: Core
tags: [dbms, dbms-module-11, sql-practice]
status: todo
---
# Node Classification

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Problem
> Each row of `tree` is a node with its parent id. Classify every node as:
> - **Root** if it has no parent,
> - **Inner** if it has a parent and at least one child,
> - **Leaf** if it has a parent and no children.
>
> Return `id` and `type`, in any order.

## Tables

**tree**

| column | type | notes |
|---|---|---|
| id | INT | primary key |
| p_id | INT | parent id; NULL for the root |

The table always describes a valid tree.

## Example

**tree**

| id | p_id |
|---|---|
| 1 | NULL |
| 2 | 1 |
| 3 | 1 |
| 4 | 2 |
| 5 | 2 |

**Output**

| id | type |
|---|---|
| 1 | Root |
| 2 | Inner |
| 3 | Leaf |
| 4 | Leaf |
| 5 | Leaf |

Node 2 is a parent of 4 and 5, so it's Inner; 3, 4 and 5 have no children.

## Hints

> [!tip]- Hint 1
> A node is a parent if its id appears in the `p_id` column of some row.

> [!tip]- Hint 2
> Check the root first (`p_id IS NULL`), then use `id IN (SELECT p_id FROM tree ...)` for Inner. Watch out: the subquery contains a NULL.

## Approach

> [!note]- Approach
> CASE branches in order: `p_id IS NULL` → 'Root'; `id IN (SELECT p_id FROM tree WHERE p_id IS NOT NULL)` → 'Inner'; else 'Leaf'.
>
> Filtering NULLs out of the subquery matters for the **NOT IN** variant (`id NOT IN (...)` with a NULL in the list is never TRUE); with IN it's harmless but good practice.
>
> **Time:** O(n) with a hashed subquery, O(n²) worst case naively.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT id,
>        CASE WHEN p_id IS NULL THEN 'Root'
>             WHEN id IN (SELECT p_id FROM tree WHERE p_id IS NOT NULL) THEN 'Inner'
>             ELSE 'Leaf' END AS type
> FROM tree;
> ```

---
[[dbms-145-special-bonus-calculation|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-147-apples-vs-oranges|Next →]]

---
course: DBMS
kind: lesson
module: 12
module_name: "CTEs and Temp Structures"
order: 162
title: "Recursive CTEs for Hierarchies"
difficulty: Core
tags: [dbms, dbms-module-12]
status: todo
---
# Recursive CTEs for Hierarchies

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 12: CTEs and Temp Structures</span>

> [!abstract] Concept
> A **recursive CTE** (`WITH RECURSIVE`) repeatedly feeds its own output back into itself. It has an **anchor member** (the starting rows) and a **recursive member** (rows derived from the previous iteration), joined with `UNION ALL`. It stops when an iteration produces **no new rows**. It's the standard way to walk **hierarchies** (org charts, categories, folders) and to **generate series**.

## Key Points

- Shape: `WITH RECURSIVE r AS (anchor UNION ALL SELECT ... FROM r JOIN ... ) SELECT ... FROM r;`
- The anchor runs once; the recursive part runs on the rows produced by the previous step only.
- Track depth with a counter column (`lvl + 1`) and build a path string for readable output.
- Always make sure recursion terminates (a `WHERE` stop condition, or a hierarchy without cycles).
- MySQL guards runaway recursion with `cte_max_recursion_depth` (default 1000).
- In MySQL the anchor's column types fix the types: widen string paths with `CAST(name AS CHAR(200))`.

## Example

```mermaid
flowchart TD
    A[Asha: CEO] --> B[Ben]
    A --> C[Cara]
    B --> D[Dev]
    B --> F[Fay]
    C --> E[Eli]
```

**Walk the org chart** from the CEO down:

```sql
WITH RECURSIVE chain AS (
    SELECT emp_id, name, manager_id, 0 AS lvl,
           CAST(name AS CHAR(200)) AS path              -- anchor: the root
    FROM employees
    WHERE manager_id IS NULL
    UNION ALL
    SELECT e.emp_id, e.name, e.manager_id, c.lvl + 1,
           CONCAT(c.path, ' > ', e.name)                 -- recursive step
    FROM employees e
    JOIN chain c ON e.manager_id = c.emp_id
)
SELECT emp_id, name, lvl, path FROM chain ORDER BY path;
```

| emp_id | name | lvl | path |
|---|---|---|---|
| 1 | Asha | 0 | Asha |
| 2 | Ben | 1 | Asha > Ben |
| 4 | Dev | 2 | Asha > Ben > Dev |
| 6 | Fay | 2 | Asha > Ben > Fay |
| 3 | Cara | 1 | Asha > Cara |
| 5 | Eli | 2 | Asha > Cara > Eli |

**Generate a number series** (useful for filling gaps):

```sql
WITH RECURSIVE n AS (
    SELECT 1 AS x
    UNION ALL
    SELECT x + 1 FROM n WHERE x < 5
)
SELECT x FROM n;      -- 1, 2, 3, 4, 5
```

## Interview Questions

> [!question]- What are the two parts of a recursive CTE?
> The anchor member, which produces the starting rows and runs once, and the recursive member, which references the CTE itself and runs repeatedly on the previous iteration's rows until it returns nothing. They're combined with UNION ALL (or UNION).

> [!question]- How do you prevent infinite recursion?
> Add a stop condition in the recursive member (e.g. `WHERE x < 100` or a depth limit), make sure the data has no cycles (or track visited ids in a path and exclude them), and rely on MySQL's cte_max_recursion_depth as a safety net.

> [!question]- Why might a recursive CTE's path column get truncated in MySQL?
> The column types are taken from the anchor member. If the anchor selects `name` (say VARCHAR(20)), later concatenations are cut to that width. Casting in the anchor, e.g. `CAST(name AS CHAR(200))`, fixes it.

---
[[dbms-161-non-recursive-ctes|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-163-most-frequently-ordered-product-s-for-each-customer|Next →]]

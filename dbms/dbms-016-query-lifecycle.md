---
course: DBMS
kind: lesson
module: 2
module_name: "Core Foundations"
order: 16
title: "Query Lifecycle"
difficulty: Core
tags: [dbms, dbms-module-2]
status: todo
---
# Query Lifecycle

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 2: Core Foundations</span>

> [!abstract] Concept
> When you send a query, it goes through a pipeline: the server **parses** it into a tree, **checks** names and privileges, the **optimizer** chooses the cheapest plan (which indexes, which join order), and the **executor** runs that plan against the storage engine and streams rows back. Understanding this pipeline explains why the **logical order** in which SQL clauses are evaluated differs from the order you write them.

## Key Points

- Steps: connection → parse → resolve/authorize → optimize → execute → return results.
- The optimizer uses **statistics** (row counts, index cardinality) to estimate costs.
- `EXPLAIN` shows the chosen plan; `EXPLAIN ANALYZE` (MySQL 8.0.18+) runs it and shows real timings.
- **Logical clause order:** `FROM` → `WHERE` → `GROUP BY` → `HAVING` → `SELECT` → `DISTINCT` → `ORDER BY` → `LIMIT`.
- That's why a `SELECT` alias can be used in `ORDER BY` but not in `WHERE`.
- MySQL 8 removed the query cache; prepared statements reuse parsing work.

## Example

```mermaid
flowchart LR
    A[SQL text] --> B[Parser: syntax tree]
    B --> C[Resolver: tables, columns, privileges]
    C --> D[Optimizer: choose plan using statistics]
    D --> E[Executor: run plan on InnoDB]
    E --> F[Result rows to client]
```

```sql
SELECT city, COUNT(*) AS n       -- 5
FROM customers                   -- 1
WHERE active = 1                 -- 2
GROUP BY city                    -- 3
HAVING COUNT(*) > 10             -- 4
ORDER BY n DESC                  -- 6 (alias works here)
LIMIT 5;                         -- 7
```

## Interview Questions

> [!question]- In what logical order are SQL clauses evaluated?
> FROM (and JOINs), WHERE, GROUP BY, HAVING, SELECT, DISTINCT, ORDER BY, LIMIT/OFFSET.

> [!question]- Why can't you use a SELECT alias in WHERE?
> WHERE is evaluated before SELECT, so the alias doesn't exist yet. ORDER BY runs after SELECT, so aliases work there.

> [!question]- What does the query optimizer do?
> It considers alternative execution plans (index choices, join orders and algorithms) and picks the one with the lowest estimated cost based on table and index statistics.

---
[[dbms-015-ddl-vs-dml|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-017-indexing-in-sql|Next →]]

---
course: DBMS
kind: lesson
module: 19
module_name: "Query Performance"
order: 213
title: "Performance & Debugging"
difficulty: Core
tags: [dbms, dbms-module-19]
status: todo
---
# Performance & Debugging

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 19: Query Performance</span>

> [!abstract] Concept
> A query that's **slow** or **wrong** is debugged the same way: reproduce it on realistic data, look at what the database is actually doing, change one thing, and measure again. This module covers the tools for that loop: a **realistic dataset** (generated with stored procedures), **`EXPLAIN` / `EXPLAIN ANALYZE`** to see the execution plan, **performance fixes** (indexes, rewrites), and **correctness debugging** (wrong joins, NULLs, duplicates).

## Key Points

- Never tune on a 10-row table: plans change completely with data size and distribution.
- Measure first: the **slow query log** (`long_query_time`) and `performance_schema` show which queries actually cost time.
- `EXPLAIN` shows the **estimated** plan; `EXPLAIN ANALYZE` (MySQL 8.0.18+) runs the query and shows **actual** rows and time.
- Most slow queries come from a **missing or unusable index**, a **full table scan**, or **returning far more rows** than needed.
- Correctness bugs usually come from **join fan-out** (duplicated rows), **NULL** comparisons, and wrong `GROUP BY` granularity.
- Change one thing at a time and compare plans before and after.

## Example

```mermaid
flowchart LR
    A[Slow or wrong query] --> B[Reproduce on realistic data]
    B --> C["EXPLAIN / EXPLAIN ANALYZE"]
    C --> D{Bottleneck?}
    D -->|full scan| E[Add or fix an index]
    D -->|too many rows| F[Filter earlier, rewrite query]
    D -->|wrong result| G[Check joins, NULLs, GROUP BY]
    E --> H[Measure again]
    F --> H
    G --> H
```

## Interview Questions

> [!question]- How do you find which queries to optimise?
> Enable the slow query log (or use performance_schema / sys.statement_analysis) to find queries with the highest total time or frequency, rather than guessing.

> [!question]- Difference between EXPLAIN and EXPLAIN ANALYZE?
> EXPLAIN shows the optimizer's estimated plan without running the query. EXPLAIN ANALYZE executes it and reports actual row counts and timings per step, so you can compare estimates with reality.

> [!question]- Why test query performance on realistic data volumes?
> The optimizer picks plans based on table size and statistics. A query that is instant on 100 rows may do a full scan on 10 million, and an index that helps at scale may be ignored on tiny tables.

---
[[dbms-212-how-the-optimizer-chooses-a-plan|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-214-raw-data-setup-and-stored-procedures|Next →]]

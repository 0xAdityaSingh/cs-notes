---
course: DBMS
kind: lesson
module: 18
module_name: "Storage and Query Execution: Missing Foundations"
order: 212
title: "How the optimizer chooses a plan"
difficulty: 
tags: [dbms, dbms-module-18]
status: todo
---
# How the optimizer chooses a plan

<span class="badge topic">DBMS</span> <span class="badge topic">Module 18: Storage and Query Execution: Missing Foundations</span>

> [!abstract] Concept
> The **query optimizer** turns your SQL into an execution plan. It considers **equivalent plans** (join orders, access methods, join algorithms), **estimates the cost** of each using table and index **statistics**, and picks the cheapest. Most slow queries are either missing an index or the optimizer **misestimated** how many rows a step returns.

## Key Points

- Pipeline: **parse → rewrite** (e.g. subquery to join, constant folding, predicate pushdown) → **plan search** → **costing** → execute.
- **Cardinality estimation:** rows per step from statistics (row counts, index cardinality, histograms in MySQL 8).
- **Cost model:** page reads, CPU per row, memory; MySQL's constants live in `mysql.server_cost` / `mysql.engine_cost`.
- **Join ordering:** with n tables there are n! orders; optimizers use dynamic programming or greedy search.
- `EXPLAIN` shows `type` (const, eq_ref, ref, range, index, ALL), `key`, `rows`, `filtered` and `Extra`.
- Fix bad plans: `ANALYZE TABLE`, histograms (`ANALYZE TABLE t UPDATE HISTOGRAM ON col`), better indexes, rewritten predicates, and only as a last resort hints (`FORCE INDEX`, `JOIN_ORDER`).

## Example

```mermaid
flowchart LR
    A[SQL text] --> B[Parser: syntax tree]
    B --> C["Rewriter: subqueries to joins, push predicates down"]
    C --> D["Plan search: join orders, access paths"]
    D --> E["Cost model + statistics: estimate rows and cost"]
    E --> F[Cheapest plan]
    F --> G[Executor]
```

```sql
EXPLAIN SELECT * FROM orders
WHERE customer_id = 7 AND created_at >= '2025-01-01';
```

| Column | Value | Meaning |
|---|---|---|
| type | range | index range scan (better than ALL = full scan) |
| key | idx_orders_cust_date | index chosen |
| rows | 42 | estimated rows to examine |
| filtered | 100.00 | % of those rows expected to pass the WHERE |
| Extra | Using index condition | filter pushed into the storage engine |

```sql
-- the estimate vs reality
EXPLAIN ANALYZE SELECT ...;   -- shows "rows=42" (estimate) next to "actual rows=40100"
ANALYZE TABLE orders;          -- refresh statistics
ANALYZE TABLE orders UPDATE HISTOGRAM ON status;
```

## Interview Questions

> [!question]- How does a cost-based optimizer choose a plan?
> It generates alternative plans (join orders, indexes, join algorithms), estimates the rows each step produces from statistics, converts that into an estimated cost (I/O + CPU), and picks the plan with the lowest cost.

> [!question]- Why might the optimizer pick a full table scan even though an index exists?
> If it estimates the query will match a large fraction of rows, scanning sequentially is cheaper than many index lookups plus clustered-index fetches. It can also be wrong because of stale or missing statistics.

> [!question]- How do you fix a query where EXPLAIN ANALYZE shows estimated rows far from actual rows?
> Refresh statistics with ANALYZE TABLE, add histograms on skewed columns, make predicates sargable, add or adjust indexes; only then consider optimizer hints like FORCE INDEX or join-order hints.

---
[[dbms-211-how-joins-and-aggregates-execute|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-213-performance-debugging|Next →]]

---
course: DBMS
kind: lesson
module: 18
module_name: "Storage and Query Execution: Missing Foundations"
order: 211
title: "How joins and aggregates execute"
difficulty: 
tags: [dbms, dbms-module-18]
status: todo
---
# How joins and aggregates execute

<span class="badge topic">DBMS</span> <span class="badge topic">Module 18: Storage and Query Execution: Missing Foundations</span>

> [!abstract] Concept
> A join or `GROUP BY` in SQL says **what** result you want; the engine has several **algorithms** to compute it. Joins run as **nested-loop**, **hash** or **sort-merge** joins; aggregates run by **sorting** or **hashing** the groups. Which one is fastest depends on table sizes, available indexes, memory and whether the input is already sorted.

## Key Points

- **Nested-loop join:** for each outer row, find matches in the inner table. With an **index** on the inner join column (index nested loop) it's the best choice when the outer side is small.
- **Block nested-loop:** reads the outer table a block of pages at a time to cut inner scans.
- **Hash join:** build a hash table on the smaller input, probe with the larger; equality joins only; MySQL 8.0.18+ uses it when no useful index exists.
- **Sort-merge join:** sort both inputs on the join key, then merge; great when inputs are already sorted (e.g. clustered index order).
- **Hash aggregation:** a hash table keyed by the group columns; **sort aggregation:** sort, then aggregate adjacent equal keys. Indexes in group order allow streaming without either.
- When hash tables or sorts exceed memory, they **spill to disk** in partitions/runs.

## Example

**Cost comparison (page I/Os).** R = 1,000 pages (100 rows/page), S = 500 pages, buffer = 52 pages, no indexes. Computed with a script:

| Algorithm | Formula | I/Os |
|---|---|---|
| Tuple nested loop | M + (M × rows per page × N) | 50,001,000 |
| Page nested loop | M + M × N | 501,000 |
| Block nested loop | M + ⌈M / (B − 2)⌉ × N | 11,000 |
| Sort-merge (2-pass sorts) | 4M + 4N + (M + N) | 7,500 |
| Grace hash join | 3 × (M + N) | 4,500 |

```mermaid
flowchart LR
    subgraph HJ[Hash join]
        B["Build: hash smaller input (S) on join key"] --> P["Probe: stream R, look up each key"]
    end
    subgraph NL[Index nested loop]
        O["For each outer row"] --> I["Seek the inner index on the join key"]
    end
```

```sql
EXPLAIN FORMAT=TREE
SELECT c.name, SUM(o.total)
FROM customers c JOIN orders o ON o.customer_id = c.id
GROUP BY c.name;
-- look for: "Nested loop inner join", "Inner hash join", "Aggregate using temporary table"
```

## Interview Questions

> [!question]- When is a nested-loop join a good choice?
> When the outer input is small and the inner table has an index on the join column: each outer row costs only a few index page reads. Without an index it degenerates to repeated full scans.

> [!question]- How does a hash join work and what are its limits?
> It builds an in-memory hash table on the smaller input's join key, then scans the larger input and probes the table for matches. It only works for equality joins and needs memory; if the build side doesn't fit it partitions both inputs to disk (Grace hash join).

> [!question]- Hash vs sort aggregation?
> Hash aggregation keeps one entry per group in a hash table, which is fast when the groups fit in memory. Sort aggregation sorts the input by the group key and aggregates adjacent rows; it's better when input is already sorted or there are too many groups for memory, and it produces sorted output.

---
[[dbms-210-file-organization-and-index-comparisons|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-212-how-the-optimizer-chooses-a-plan|Next →]]

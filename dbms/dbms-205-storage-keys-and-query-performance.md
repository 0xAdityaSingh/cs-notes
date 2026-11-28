---
course: DBMS
kind: lesson
module: 17
module_name: "Data Storage, Keys, and Query Optimization"
order: 205
title: "Storage, Keys and Query Performance"
difficulty: Pro
tags: [dbms, dbms-module-17]
status: todo
---
# Storage, Keys and Query Performance

<span class="badge pro">Pro</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 17: Data Storage, Keys, and Query Optimization</span>

> [!abstract] Concept
> Query speed is decided by **how many pages the database has to read**. To reason about that you need to know where rows physically live (InnoDB stores them **inside the primary-key B+ tree**), how indexes point to rows, and how the choice of keys and indexes changes the work for each query. This module builds that model from the ground up.

## Key Points

- Disk and memory are organised in **pages** (InnoDB: 16 KB); the unit of I/O is a page, not a row.
- The **buffer pool** caches pages in RAM; a query is fast when its pages are already cached.
- InnoDB tables are **clustered**: the table *is* the primary-key B+ tree.
- **Secondary indexes** store the indexed columns plus the **primary key**, not a row pointer.
- A bad primary key (random, wide) slows inserts and bloats every secondary index.
- The **optimizer** picks between full scans and index paths using statistics and cost estimates.
- `EXPLAIN` shows the plan; `EXPLAIN ANALYZE` shows what actually happened.

## Example

```mermaid
flowchart LR
    Q[Query] --> O[Optimizer: pick a plan]
    O --> BP{"Pages in buffer pool?"}
    BP -->|Yes| M[Read from RAM: fast]
    BP -->|No| D[Read 16 KB pages from disk: slow]
    D --> M
    M --> R[Rows returned]
```

## Interview Questions

> [!question]- Why do databases think in pages instead of rows?
> Storage is read and written in blocks, and the database caches and logs whole pages. A query's cost is roughly the number of pages it touches, so the goal is to make queries touch fewer pages.

> [!question]- What is the InnoDB buffer pool?
> The in-memory cache of data and index pages. Reads check it first; misses load pages from disk. It's typically sized to hold the working set (often 50–75% of RAM on a dedicated server).

> [!question]- What does it mean that InnoDB tables are clustered?
> Rows are stored inside the leaf pages of the primary-key B+ tree, physically ordered by primary key. There's no separate heap of rows.

---
[[dbms-204-employee-salary|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-206-where-rows-actually-live|Next →]]

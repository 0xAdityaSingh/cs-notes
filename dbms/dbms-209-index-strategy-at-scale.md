---
course: DBMS
kind: lesson
module: 17
module_name: "Data Storage, Keys, and Query Optimization"
order: 209
title: "Index Strategy at Scale"
difficulty: Pro
tags: [dbms, dbms-module-17]
status: todo
---
# Index Strategy at Scale

<span class="badge pro">Pro</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 17: Data Storage, Keys, and Query Optimization</span>

> [!abstract] Concept
> An **index strategy** means designing indexes for your real **query patterns**, not for individual columns. A good index lets the database **filter, sort and fetch** with as few page reads as possible. Every index also costs write speed, memory and disk, so at scale you keep the smallest set that serves the important queries.

## Key Points

- **Composite index leftmost prefix:** an index on `(a, b, c)` serves filters on `a`, `a,b`, `a,b,c`, but not `b` alone or `c` alone.
- Column order: **equality columns first**, then the **range** or **sort** column; the index stops helping after the first range predicate.
- An index can satisfy `ORDER BY` when the sort matches the index order → no filesort.
- **Covering indexes** avoid the clustered-index lookup for hot queries.
- **Selectivity:** indexing a low-cardinality column alone (e.g. `is_active`) rarely helps.
- Functions on columns (`WHERE YEAR(created_at) = 2025`) prevent index use: rewrite as a range or use a **functional index**.
- Each index slows INSERT/UPDATE/DELETE: find unused ones (`sys.schema_unused_indexes`) and drop them.

## Example

```sql
CREATE INDEX idx_orders_cust_status_date
    ON orders (customer_id, status, created_at);
```

| Query | Uses index? | Why |
|---|---|---|
| `WHERE customer_id = 7` | Yes | leftmost prefix |
| `WHERE customer_id = 7 AND status = 'PAID'` | Yes | first two columns |
| `WHERE customer_id = 7 AND status = 'PAID' ORDER BY created_at DESC` | Yes, including the sort | equality, equality, then sort column |
| `WHERE status = 'PAID'` | No | skips the leftmost column |
| `WHERE customer_id = 7 AND created_at > '2025-01-01'` | Partly | uses `customer_id`, then filters dates within that range |
| `WHERE customer_id > 7 AND status = 'PAID'` | Partly | the range on the first column stops `status` from narrowing the search |

```sql
-- index-killer rewrite
-- bad:  WHERE YEAR(created_at) = 2025
-- good: WHERE created_at >= '2025-01-01' AND created_at < '2026-01-01'

-- covering version for a hot listing query
CREATE INDEX idx_orders_list ON orders (customer_id, created_at, status, total);
SELECT created_at, status, total FROM orders
WHERE customer_id = 7 ORDER BY created_at DESC LIMIT 20;   -- EXPLAIN: Using index
```

## Interview Questions

> [!question]- What is the leftmost prefix rule?
> A composite index on (a, b, c) is sorted by a, then b, then c, so it can only be searched using a leading prefix: a; a and b; or a, b and c. A filter on b or c alone can't use it to seek.

> [!question]- How do you order columns in a composite index?
> Put columns compared with equality first, then the column used for a range or ORDER BY. After the first range condition, later columns can no longer narrow the index seek.

> [!question]- Why might adding more indexes make a system slower?
> Every INSERT, UPDATE and DELETE must maintain every index, so writes get slower, more memory is needed for the buffer pool, and the optimizer has more plans to consider. Unused or redundant indexes are pure cost.

---
[[dbms-208-why-the-wrong-primary-key-can-quietly-destroy-you|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-210-file-organization-and-index-comparisons|Next →]]

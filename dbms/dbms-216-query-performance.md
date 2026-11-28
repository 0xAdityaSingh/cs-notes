---
course: DBMS
kind: lesson
module: 19
module_name: "Query Performance"
order: 216
title: "Query Performance"
difficulty: Pro
tags: [dbms, dbms-module-19]
status: todo
---
# Query Performance

<span class="badge pro">Pro</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 19: Query Performance</span>

> [!abstract] Concept
> Most query performance work comes down to **reading fewer rows** and **doing less work per row**. The main levers are the right **indexes** (including composite and covering ones), writing **sargable** predicates the index can use, avoiding needless work like `SELECT *` and huge sorts, and paginating efficiently.

## Key Points

- **Composite index order matters:** equality columns first, then the range/sort column. `(customer_id, created_at)` serves `WHERE customer_id = ? ORDER BY created_at`.
- **Leftmost prefix rule:** an index on `(a, b, c)` helps filters on `a`, `a,b`, `a,b,c`, but not on `b` alone.
- **Non-sargable predicates** kill index use: `WHERE YEAR(created_at) = 2024` → rewrite as `created_at >= '2024-01-01' AND created_at < '2025-01-01'`.
- Leading wildcards (`LIKE '%abc'`) and implicit type conversions (comparing a VARCHAR column with a number) also prevent index use.
- **Covering indexes** include every column the query needs, avoiding table lookups.
- **Keyset pagination** (`WHERE id > last_id ORDER BY id LIMIT 20`) beats `LIMIT 20 OFFSET 100000`, which still reads and discards 100,000 rows.
- Every index speeds reads but slows writes and uses space: index for real query patterns only.

## Example

```sql
-- Slow: function on the column, the index on created_at can't be used
SELECT COUNT(*) FROM orders WHERE YEAR(created_at) = 2024;

-- Fast: sargable range on the raw column
SELECT COUNT(*) FROM orders
WHERE created_at >= '2024-01-01' AND created_at < '2025-01-01';

-- Composite index serving filter + sort, no filesort
CREATE INDEX idx_cust_created ON orders (customer_id, created_at);
SELECT id, amount, created_at
FROM orders
WHERE customer_id = 42
ORDER BY created_at DESC
LIMIT 10;

-- Keyset pagination instead of a large OFFSET
SELECT id, amount FROM orders
WHERE id > 100000      -- last id from the previous page
ORDER BY id
LIMIT 20;
```

## Interview Questions

> [!question]- What is a sargable predicate?
> A condition the database can satisfy with an index seek, typically a comparison on the bare column (col = ?, col > ?, col BETWEEN). Wrapping the column in a function or calculation usually makes it non-sargable.

> [!question]- Why is LIMIT with a large OFFSET slow and what's the alternative?
> The database must still read and discard all the offset rows before returning the page. Keyset (seek) pagination filters with WHERE id > last_seen_id using an index, so each page costs the same.

> [!question]- Given an index on (a, b, c), which WHERE clauses can use it?
> Those that filter on a leftmost prefix: a; a and b; a, b and c (equality on the earlier columns, possibly a range on the last used one). A filter on b or c alone can't seek using it.

---
[[dbms-215-debugging-queries-with-explain|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-217-debugging-correctness|Next →]]

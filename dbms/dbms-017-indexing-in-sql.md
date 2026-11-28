---
course: DBMS
kind: lesson
module: 2
module_name: "Core Foundations"
order: 17
title: "Indexing in SQL"
difficulty: Core
tags: [dbms, dbms-module-2]
status: todo
---
# Indexing in SQL

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 2: Core Foundations</span>

> [!abstract] Concept
> An **index** is a separate data structure (in MySQL InnoDB, a **B+ tree**) that keeps column values sorted with pointers to their rows, so the database can find matching rows in **O(log n)** instead of scanning the whole table. Indexes speed up reads (`WHERE`, `JOIN`, `ORDER BY`) but cost storage and slow down writes.

## Key Points

- **Clustered index** (InnoDB primary key): the table rows themselves are stored in the B+ tree leaves.
- **Secondary index:** leaves store the indexed value + the primary key; lookups then fetch the row by PK.
- **Composite index** `(a, b, c)` follows the **leftmost-prefix rule**: helps `a`, `a,b`, `a,b,c`, not `b` alone.
- **Covering index:** contains every column a query needs, so no table lookup.
- Indexes are useless when you wrap the column in a function (`WHERE YEAR(d) = 2025`) or use a leading wildcard (`LIKE '%x'`).
- Each index slows `INSERT`/`UPDATE`/`DELETE`; index what you actually query.

## Example

```sql
CREATE INDEX idx_orders_customer_date ON orders (customer_id, order_date);

-- uses the index (leftmost prefix)
SELECT * FROM orders WHERE customer_id = 7 AND order_date >= '2025-01-01';

-- can't use it efficiently (skips the leftmost column)
SELECT * FROM orders WHERE order_date >= '2025-01-01';

EXPLAIN SELECT * FROM orders WHERE customer_id = 7;   -- type: ref, key: idx_orders_customer_date
SHOW INDEX FROM orders;
DROP INDEX idx_orders_customer_date ON orders;
```

A B+ tree index on values 5–40: internal nodes route searches, leaves hold the sorted keys.

![[tree-dea90653.svg]]

## Interview Questions

> [!question]- Why do indexes speed up queries?
> They keep keys sorted in a balanced B+ tree, so finding a value takes a few page reads (O(log n)) instead of scanning every row.

> [!question]- What is the leftmost-prefix rule?
> A composite index on (a, b, c) can serve conditions on a, on a and b, or on a, b and c, but not on b or c alone, because the index is sorted by a first.

> [!question]- What are the costs of indexes?
> Extra disk and memory, and slower writes, since every INSERT, UPDATE or DELETE must also update each affected index.

---
[[dbms-016-query-lifecycle|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-018-abstraction-schemas-and-data-independence|Next →]]

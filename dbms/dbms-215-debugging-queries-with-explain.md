---
course: DBMS
kind: lesson
module: 19
module_name: "Query Performance"
order: 215
title: "Debugging Queries with EXPLAIN"
difficulty: Pro
tags: [dbms, dbms-module-19]
status: todo
---
# Debugging Queries with EXPLAIN

<span class="badge pro">Pro</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 19: Query Performance</span>

> [!abstract] Concept
> `EXPLAIN` shows **how MySQL will execute** a query: the order tables are read, the **access type** for each, which **index** is used, how many **rows** it expects to examine, and extra operations like sorting. Reading it is the core skill for query tuning.

## Key Points

- **type** (access method), best to worst: `system`/`const` → `eq_ref` → `ref` → `range` → `index` (full index scan) → `ALL` (full table scan).
- **possible_keys** = indexes that could be used; **key** = the index actually chosen (NULL = none).
- **rows** = estimated rows examined; **filtered** = estimated % that survive the WHERE condition.
- **Extra**: `Using index` (covering index, no table lookup), `Using where`, `Using filesort` (extra sort step), `Using temporary` (temp table, often from GROUP BY / DISTINCT).
- `EXPLAIN FORMAT=TREE` and `EXPLAIN ANALYZE` show the plan as a tree with costs; ANALYZE adds **actual** rows, loops and time.
- Big gap between estimated and actual rows → stale statistics → run `ANALYZE TABLE`.

## Example

```sql
EXPLAIN SELECT id, amount FROM orders WHERE customer_id = 42;
```

Before adding an index:

| id | select_type | table | type | possible_keys | key | rows | filtered | Extra |
|---|---|---|---|---|---|---|---|---|
| 1 | SIMPLE | orders | ALL | NULL | NULL | 998,214 | 10.00 | Using where |

```sql
CREATE INDEX idx_orders_customer ON orders (customer_id);
```

After:

| id | select_type | table | type | possible_keys | key | rows | filtered | Extra |
|---|---|---|---|---|---|---|---|---|
| 1 | SIMPLE | orders | ref | idx_orders_customer | idx_orders_customer | 20 | 100.00 | NULL |

The access type went from `ALL` (scan about a million rows) to `ref` (about 20 index lookups).

## Interview Questions

> [!question]- What does type = ALL mean in EXPLAIN?
> A full table scan: MySQL reads every row of the table. It's usually the first thing to fix on large tables, typically with an index on the filtered or joined column.

> [!question]- What does 'Using index' in Extra mean?
> The query can be answered entirely from the index (a covering index), so MySQL doesn't need to read the table rows themselves.

> [!question]- What does 'Using filesort' indicate and how can you avoid it?
> MySQL must sort rows in an extra step because no index provides the requested ORDER BY order. An index whose column order matches the WHERE equality columns followed by the ORDER BY columns can remove it.

---
[[dbms-214-raw-data-setup-and-stored-procedures|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-216-query-performance|Next →]]

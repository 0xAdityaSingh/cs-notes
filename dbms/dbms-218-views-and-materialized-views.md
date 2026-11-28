---
course: DBMS
kind: lesson
module: 20
module_name: "Views, Database-Side Logic and Safe SQL"
order: 218
title: "Views and Materialized Views"
difficulty: 
tags: [dbms, dbms-module-20]
status: todo
---
# Views and Materialized Views

<span class="badge topic">DBMS</span> <span class="badge topic">Module 20: Views, Database-Side Logic and Safe SQL</span>

> [!abstract] Concept
> A **view** is a **saved query** that behaves like a virtual table: selecting from it runs the underlying query every time. A **materialized view** stores the query's **result** physically and must be **refreshed**. MySQL has ordinary views but **no native materialized views**; you emulate them with a summary table refreshed by a scheduled job or triggers.

## Key Points

- `CREATE VIEW v AS SELECT ...`; query it like a table: `SELECT * FROM v WHERE ...`.
- Uses: hide complexity, give a stable interface, and **restrict access** (grant SELECT on the view, not the base table).
- Simple single-table views can be **updatable**; views with aggregates, DISTINCT, GROUP BY or UNION are not.
- `WITH CHECK OPTION` rejects writes through the view that would produce rows outside the view's WHERE.
- A regular view **doesn't speed anything up**: it's expanded or merged into the outer query.
- **Materialized view** (PostgreSQL `CREATE MATERIALIZED VIEW`, `REFRESH`): fast reads, stale data between refreshes.
- MySQL emulation: a summary table + `CREATE EVENT` (event scheduler) or triggers to keep it current.

## Example

```sql
-- View: always current, computed on every read
CREATE VIEW customer_totals AS
SELECT customer_id, COUNT(*) AS orders, SUM(amount) AS total
FROM orders
GROUP BY customer_id;

SELECT * FROM customer_totals WHERE total > 5000;

-- "Materialized" in MySQL: a real table refreshed every hour
CREATE TABLE customer_totals_mv (
  customer_id INT PRIMARY KEY,
  orders      INT,
  total       DECIMAL(12,2)
);

CREATE EVENT refresh_customer_totals
ON SCHEDULE EVERY 1 HOUR
DO
  REPLACE INTO customer_totals_mv
  SELECT customer_id, COUNT(*), SUM(amount) FROM orders GROUP BY customer_id;
```

| | View | Materialized view |
|---|---|---|
| Stores data | No (query only) | Yes (result set) |
| Freshness | Always current | As of last refresh |
| Read speed | Same as the query | Fast (precomputed) |
| MySQL support | Native | Emulate with table + event/trigger |

## Interview Questions

> [!question]- Difference between a view and a materialized view?
> A view stores only the query and runs it on every access, so it's always current. A materialized view stores the computed result, giving fast reads but data that's stale until refreshed.

> [!question]- Does a view improve query performance?
> Generally no. MySQL merges the view's query into the outer query (or builds a temporary table), so the cost is the same as running the underlying query directly.

> [!question]- How can views be used for security?
> Grant users SELECT on a view that exposes only certain columns or rows, without granting access to the underlying table.

---
[[dbms-217-debugging-correctness|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-219-triggers-functions-and-procedures|Next →]]

---
course: DBMS
kind: lesson
module: 16
module_name: "Data Modification and Schema Evolution"
order: 198
title: "UPDATE"
difficulty: Basic
tags: [dbms, dbms-module-16]
status: todo
---
# UPDATE

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 16: Data Modification and Schema Evolution</span>

> [!abstract] Concept
> `UPDATE` changes column values in existing rows. The `WHERE` clause chooses which rows; **without it, every row changes**. The new values can be constants, expressions over the row's current values, `CASE` logic, or values from another table through a join.

## Key Points

- `UPDATE t SET a = ..., b = ... WHERE ...`: all assignments use the row's values, but MySQL applies single-table assignments **left to right** (later ones see earlier changes).
- **Multi-table update:** `UPDATE a JOIN b ON ... SET a.x = b.y WHERE ...`.
- MySQL can't select from the **same table** in a subquery of an UPDATE (error 1093); wrap it in a derived table or join to an aggregate.
- `ORDER BY ... LIMIT n` is allowed on single-table updates, useful for batching.
- Safe mode (`sql_safe_updates`) rejects UPDATEs without a key-based WHERE or LIMIT.
- An UPDATE locks the rows it scans in InnoDB; without an index on the WHERE columns it can lock far more than it changes.

## Example

```sql
-- conditional raise with CASE
UPDATE employee
SET salary = CASE
        WHEN rating = 5 THEN salary * 1.15
        WHEN rating = 4 THEN salary * 1.10
        ELSE salary
    END
WHERE review_year = 2025;

-- copy values from another table
UPDATE orders o
JOIN customers c ON c.id = o.customer_id
SET o.ship_country = c.country
WHERE o.ship_country IS NULL;

-- error 1093: can't reference employee in a subquery here
-- UPDATE employee SET salary = salary * 1.1
-- WHERE salary < (SELECT AVG(salary) FROM employee);

-- fix: join to a derived table (it's materialised first)
UPDATE employee e
JOIN (SELECT AVG(salary) AS avg_sal FROM employee) a
SET e.salary = e.salary * 1.1
WHERE e.salary < a.avg_sal;
```

## Interview Questions

> [!question]- What happens if you run UPDATE without WHERE?
> Every row in the table is updated. In production this is a classic incident, which is why MySQL offers sql_safe_updates and why you should preview with a SELECT and run it inside a transaction.

> [!question]- How do you update a table using values from another table in MySQL?
> With a multi-table UPDATE: UPDATE t1 JOIN t2 ON t1.k = t2.k SET t1.col = t2.col WHERE ... .

> [!question]- Why does `UPDATE emp SET ... WHERE salary < (SELECT AVG(salary) FROM emp)` fail in MySQL?
> MySQL doesn't allow modifying a table while selecting from the same table in a subquery (error 1093). Wrap the aggregate in a derived table (it's materialised before the update) or join to it.

---
[[dbms-197-upsert|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-199-delete|Next →]]

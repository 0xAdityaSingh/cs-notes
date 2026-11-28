---
course: DBMS
kind: lesson
module: 8
module_name: "Set Operations"
order: 65
title: "Merging Query Results"
difficulty: Core
tags: [dbms, dbms-module-8]
status: todo
---
# Merging Query Results

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 8: Set Operations</span>

> [!abstract] Concept
> **Set operations** combine the results of two or more `SELECT` statements **vertically**: rows from one query are stacked on rows from another. Joins combine tables **side by side** (more columns); set operations combine them **top to bottom** (more rows). SQL has `UNION`, `UNION ALL`, `INTERSECT` and `EXCEPT`.

## Key Points

- Every query must return the **same number of columns**, with **compatible types**, in the **same order**.
- Column names in the result come from the **first** query.
- `ORDER BY` and `LIMIT` apply to the **whole combined result** and go at the very end.
- `UNION` removes duplicates; `UNION ALL` keeps them; `INTERSECT` keeps rows in both; `EXCEPT` keeps rows in the first but not the second.
- MySQL supports `INTERSECT` and `EXCEPT` only from **8.0.31**; older versions need `IN` / `EXISTS` / joins instead.
- Typical uses: merging data split across tables (archive + live, per-region tables), unpivoting columns into rows, comparing two lists.

## Example

`customers_2023`

| name |
|---|
| Asha |
| Ravi |
| Meera |

`customers_2024`

| name |
|---|
| Ravi |
| John |
| Meera |

```mermaid
flowchart LR
    A["Query 1 rows"] --> U{"Set operator"}
    B["Query 2 rows"] --> U
    U -->|UNION| R1["All distinct rows: 4"]
    U -->|UNION ALL| R2["All rows: 6"]
    U -->|INTERSECT| R3["Rows in both: Meera, Ravi"]
    U -->|EXCEPT| R4["Only in first: Asha"]
```

```sql
SELECT name FROM customers_2023
UNION
SELECT name FROM customers_2024
ORDER BY name;   -- applies to the combined result
```

## Interview Questions

> [!question]- What rules must queries follow to be combined with UNION?
> They must return the same number of columns, with compatible data types, in the same order. The result's column names come from the first query.

> [!question]- Join vs set operation?
> A join combines tables horizontally, adding columns by matching rows on a condition. A set operation combines query results vertically, adding rows from one result to another.

> [!question]- Where does ORDER BY go in a UNION query?
> Once, at the end; it sorts the combined result. To sort an individual branch (e.g. with LIMIT), wrap that branch in parentheses.

---
[[dbms-064-email-duplicates|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-066-union|Next →]]

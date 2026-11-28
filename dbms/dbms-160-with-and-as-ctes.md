---
course: DBMS
kind: lesson
module: 12
module_name: "CTEs and Temp Structures"
order: 160
title: "WITH and AS (CTEs)"
difficulty: Core
tags: [dbms, dbms-module-12]
status: todo
---
# WITH and AS (CTEs)

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 12: CTEs and Temp Structures</span>

> [!abstract] Concept
> A CTE starts with **`WITH name AS (subquery)`** and is followed by the main query that uses it. You can define **several CTEs** in one `WITH`, separated by commas, and each can refer to the ones defined before it. Optionally list column names: `WITH name (col1, col2) AS (...)`.

## Key Points

- Syntax: `WITH cte_name AS (SELECT ...) SELECT ... FROM cte_name;`
- Multiple CTEs: `WITH a AS (...), b AS (SELECT ... FROM a) SELECT ...` (only one `WITH` keyword).
- A later CTE can reference an earlier one, not the other way round (unless `RECURSIVE`).
- Column list form: `WITH totals (dept, total) AS (SELECT dept, SUM(salary) ...)`.
- CTEs also work at the start of `INSERT ... SELECT`, `UPDATE` and `DELETE` statements in MySQL 8.
- The optimizer may **merge** a CTE into the main query or **materialize** it once; you write it for clarity either way.

## Example

```sql
WITH eng AS (                       -- step 1: filter
    SELECT * FROM employees WHERE dept = 'Eng'
),
stats AS (                          -- step 2: summarise step 1
    SELECT COUNT(*) AS headcount, MAX(salary) AS top_salary
    FROM eng
)
SELECT headcount, top_salary FROM stats;
```

With `employees` = Asha (Eng, 120000), Ben (Eng, 90000), Cara (Sales, 70000), Dev (Eng, 80000), Eli (Sales, 60000), Fay (Eng, 70000):

| headcount | top_salary |
|---|---|
| 4 | 120000 |

```mermaid
flowchart LR
    T[(employees)] --> A["eng: WHERE dept = 'Eng'"]
    A --> B["stats: COUNT, MAX"]
    B --> R[Final SELECT]
```

## Interview Questions

> [!question]- How do you define two CTEs in one query?
> Use a single WITH followed by comma-separated definitions: `WITH a AS (...), b AS (...) SELECT ...`. Writing WITH twice is a syntax error.

> [!question]- Can a CTE reference another CTE?
> Yes, a CTE can use any CTE defined earlier in the same WITH clause. Referring to a later one (or itself) needs WITH RECURSIVE.

> [!question]- Does a CTE improve performance?
> Not by itself. It's mainly for readability. MySQL may merge it into the outer query or materialize it once; when it's referenced several times, materialization can avoid recomputing it.

---
[[dbms-159-ctes-and-temporary-tables|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-161-non-recursive-ctes|Next →]]

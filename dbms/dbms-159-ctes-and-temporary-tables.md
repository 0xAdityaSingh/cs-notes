---
course: DBMS
kind: lesson
module: 12
module_name: "CTEs and Temp Structures"
order: 159
title: "CTEs and Temporary Tables"
difficulty: Core
tags: [dbms, dbms-module-12]
status: todo
---
# CTEs and Temporary Tables

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 12: CTEs and Temp Structures</span>

> [!abstract] Concept
> Long queries get hard to read when subqueries are nested three levels deep. **CTEs (Common Table Expressions)** and **temporary tables** both let you give an intermediate result a **name** and build the final query in steps. A CTE lives only for **one statement**; a temporary table lives for the whole **session** and can be indexed and reused.

## Key Points

- **CTE:** `WITH name AS (SELECT ...) SELECT ... FROM name`; exists only while that one statement runs.
- **Temporary table:** `CREATE TEMPORARY TABLE t AS SELECT ...`; visible only to your session, dropped automatically when the session ends.
- CTEs improve **readability** and let one intermediate result be referenced several times in the same query.
- Temp tables are better when a costly result is reused across **many statements**, or needs its own **index**.
- MySQL 8.0+ supports CTEs, including `WITH RECURSIVE`; MySQL 5.7 does not.
- In MySQL a temporary table can't be referenced twice in the same query (e.g. a self-join), but a CTE can.

## Example

The same question answered both ways: *employees paid above their department's average*.

```sql
-- CTE: one statement
WITH dept_avg AS (
    SELECT dept, AVG(salary) AS avg_sal
    FROM employees
    GROUP BY dept
)
SELECT e.name, e.dept, e.salary, d.avg_sal
FROM employees e
JOIN dept_avg d ON d.dept = e.dept
WHERE e.salary > d.avg_sal;

-- Temporary table: survives for the session
CREATE TEMPORARY TABLE dept_avg AS
SELECT dept, AVG(salary) AS avg_sal FROM employees GROUP BY dept;

SELECT e.name, e.dept, e.salary, d.avg_sal
FROM employees e JOIN dept_avg d ON d.dept = e.dept
WHERE e.salary > d.avg_sal;

DROP TEMPORARY TABLE dept_avg;
```

| | CTE | Temporary table |
|---|---|---|
| Lifetime | One statement | Session (until dropped / disconnect) |
| Visible to | That statement | Your session only |
| Can be indexed | No | Yes |
| Reuse across statements | No | Yes |
| Recursion | `WITH RECURSIVE` | No |

## Interview Questions

> [!question]- Difference between a CTE and a temporary table?
> A CTE is a named result that exists only for the single statement it belongs to. A temporary table is a real table stored for the session: it can be queried by many statements, indexed and modified, and disappears when the session ends.

> [!question]- When would you choose a temporary table over a CTE?
> When an expensive intermediate result is reused by several later statements, when it benefits from an index, or when you need to update it step by step (e.g. in a stored procedure or ETL job).

> [!question]- Are temporary tables visible to other connections?
> No. A temporary table belongs to the session that created it; another connection can even create its own temporary table with the same name.

---
[[dbms-158-exceeding-tweet-length|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-160-with-and-as-ctes|Next →]]

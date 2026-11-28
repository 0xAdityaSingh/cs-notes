---
course: DBMS
kind: lesson
module: 12
module_name: "CTEs and Temp Structures"
order: 161
title: "Non-Recursive CTEs"
difficulty: Core
tags: [dbms, dbms-module-12]
status: todo
---
# Non-Recursive CTEs

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 12: CTEs and Temp Structures</span>

> [!abstract] Concept
> A **non-recursive CTE** is simply a named subquery: it runs once (logically) and its rows feed the main query. It's the go-to tool for breaking a complex query into **readable steps**: filter → aggregate → rank → pick, instead of nesting subqueries inside each other.

## Key Points

- Replaces **derived tables** (`FROM (SELECT ...) AS t`) with a name defined up front.
- Can be referenced **multiple times** in the main query (e.g. joined to itself).
- Common pattern: aggregate in a CTE, then join back to the detail rows.
- Another common pattern: compute a window function in a CTE, then filter on it (you can't filter a window function in `WHERE` directly).
- Keep each CTE doing one job and give it a descriptive name.

## Example

**Top earner per department**: window function in a CTE, filter outside.

```sql
WITH ranked AS (
    SELECT name, dept, salary,
           RANK() OVER (PARTITION BY dept ORDER BY salary DESC) AS rnk
    FROM employees
)
SELECT name, dept, salary
FROM ranked
WHERE rnk = 1;
```

| name | dept | salary |
|---|---|---|
| Asha | Eng | 120000 |
| Cara | Sales | 70000 |

**Above department average**: aggregate in a CTE, join back to detail rows.

```sql
WITH dept_avg AS (
    SELECT dept, AVG(salary) AS avg_sal FROM employees GROUP BY dept
)
SELECT e.name, e.dept, e.salary, d.avg_sal
FROM employees e JOIN dept_avg d ON d.dept = e.dept
WHERE e.salary > d.avg_sal;
```

| name | dept | salary | avg_sal |
|---|---|---|---|
| Asha | Eng | 120000 | 90000.0000 |
| Cara | Sales | 70000 | 65000.0000 |

## Interview Questions

> [!question]- Why put a window function inside a CTE before filtering?
> Window functions are evaluated after WHERE, so `WHERE RANK() ... = 1` is invalid. Computing the rank in a CTE (or derived table) turns it into an ordinary column that the outer query can filter.

> [!question]- CTE vs derived table?
> They're logically equivalent for a single use. A CTE is named up front, reads top to bottom, and can be referenced several times in the query; a derived table is written inline and must be repeated to be reused.

> [!question]- Can a non-recursive CTE be joined to itself?
> Yes. For example, `WITH m AS (...) SELECT ... FROM m a JOIN m b ON ...` compares rows of the same intermediate result, which a MySQL temporary table can't do.

---
[[dbms-160-with-and-as-ctes|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-162-recursive-ctes-for-hierarchies|Next →]]

---
course: DBMS
kind: lesson
module: 10
module_name: "Subqueries"
order: 109
title: "Everything about Subqueries"
difficulty: Core
tags: [dbms, dbms-module-10]
status: todo
---
# Everything about Subqueries

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Concept
> A **subquery** is a `SELECT` nested inside another SQL statement. The inner query produces a value, a list or a table that the outer query uses. Subqueries let you answer "compare against something you first have to compute" questions, like *employees earning more than the average*, in a single statement.

## Key Points

- **Scalar subquery:** returns exactly one value; usable anywhere a value is (`WHERE salary > (SELECT AVG(salary) ...)`, `SELECT` list).
- **Row / list subquery:** returns one column of many rows; used with `IN`, `NOT IN`, `ANY`, `ALL`.
- **Table (derived table) subquery:** used in `FROM`; MySQL requires an alias (`FROM (SELECT ...) AS t`).
- **Non-correlated:** runs independently of the outer query (conceptually once). **Correlated:** references outer columns, so it's evaluated per outer row.
- `EXISTS` / `NOT EXISTS` test whether the subquery returns any row at all.
- Many subqueries can be rewritten as joins; the optimizer often does this itself (semi-join).
- A scalar subquery that returns more than one row is an error.

## Example

All lesson examples in this module use these two tables:

**departments**

| id | name |
|---|---|
| 1 | Engineering |
| 2 | Sales |
| 3 | HR |
| 4 | Legal |

**employees**

| id | name | dept_id | salary | manager_id |
|---|---|---|---|---|
| 1 | Asha | 1 | 120000 | NULL |
| 2 | Ravi | 1 | 95000 | 1 |
| 3 | Meera | 2 | 70000 | 1 |
| 4 | Kabir | 2 | 82000 | 3 |
| 5 | Zoya | 3 | 60000 | 1 |
| 6 | Dev | NULL | 50000 | 3 |

**Scalar subquery:** employees paid more than the company average (79,500):

```sql
SELECT name, salary
FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);
```

| name | salary |
|---|---|
| Asha | 120000 |
| Ravi | 95000 |
| Kabir | 82000 |

**Derived table:** average salary per department, then keep departments above 70,000:

```sql
SELECT dept_id, avg_salary
FROM (SELECT dept_id, AVG(salary) AS avg_salary
      FROM employees
      WHERE dept_id IS NOT NULL
      GROUP BY dept_id) AS d
WHERE avg_salary > 70000;
```

| dept_id | avg_salary |
|---|---|
| 1 | 107500.0 |
| 2 | 76000.0 |

```mermaid
flowchart LR
    A[Subquery] --> B["Scalar: one value"]
    A --> C["List: one column, many rows"]
    A --> D["Table: derived table in FROM"]
    A --> E["Correlated: refers to outer row"]
    B --> B1["WHERE salary > (SELECT AVG...)"]
    C --> C1["IN / NOT IN / ANY / ALL"]
    D --> D1["FROM (SELECT ...) AS t"]
    E --> E1["EXISTS, per-row comparisons"]
```

## Interview Questions

> [!question]- What types of subqueries are there?
> Scalar (single value), row/list (single column, used with IN, ANY, ALL), table or derived table (in FROM, needs an alias in MySQL), and correlated subqueries, which reference columns of the outer query.

> [!question]- Correlated vs non-correlated subquery?
> A non-correlated subquery is independent and can be evaluated once. A correlated subquery references the outer row, so logically it is evaluated once per outer row (though optimizers may rewrite it into a join).

> [!question]- Subquery or join, which should you use?
> Use whichever expresses the question most clearly. Joins are natural when you need columns from both tables; IN/EXISTS subqueries are clearer for existence tests. Modern optimizers often transform one into the other, so check EXPLAIN when performance matters.

---
[[dbms-108-suggested-pages|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-110-introduction-to-subqueries-in|Next →]]

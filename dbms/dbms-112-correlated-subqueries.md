---
course: DBMS
kind: lesson
module: 10
module_name: "Subqueries"
order: 112
title: "Correlated Subqueries"
difficulty: Core
tags: [dbms, dbms-module-10]
status: todo
---
# Correlated Subqueries

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Concept
> A **correlated subquery** refers to a column of the **outer** query, so its result depends on the current outer row. Logically it runs **once per outer row**. It's the natural way to express per-row comparisons such as "employees who earn more than the average **of their own department**".

## Key Points

- The inner query references an outer alias, e.g. `WHERE e2.dept_id = e.dept_id`.
- Can appear in `WHERE`, `SELECT` (scalar per row) or `HAVING`.
- Naively O(outer rows × inner work); indexes on the correlated column are essential.
- Optimizers may decorrelate it into a join with a grouped derived table.
- Window functions (`AVG(salary) OVER (PARTITION BY dept_id)`) often replace correlated subqueries more efficiently.
- Watch NULLs: a NULL correlation key never matches, so the inner aggregate is NULL.

## Example

Employees who earn more than the average salary **in their own department**:

```sql
SELECT e.name, e.dept_id, e.salary
FROM employees e
WHERE e.salary > (
    SELECT AVG(e2.salary)
    FROM employees e2
    WHERE e2.dept_id = e.dept_id        -- correlated: depends on the outer row
);
```

| name | dept_id | salary |
|---|---|---|
| Asha | 1 | 120000 |
| Kabir | 2 | 82000 |

Engineering averages 107,500 (Asha qualifies) and Sales averages 76,000 (Kabir qualifies). Zoya is alone in HR, so she can't beat her own average. Dev has a NULL `dept_id`, so the inner average is NULL and he's excluded.

**Correlated subquery in SELECT:** each employee's headcount in their department:

```sql
SELECT e.name,
       (SELECT COUNT(*) FROM employees e2 WHERE e2.dept_id = e.dept_id) AS dept_size
FROM employees e;
```

| name | dept_size |
|---|---|
| Asha | 2 |
| Ravi | 2 |
| Meera | 2 |
| Kabir | 2 |
| Zoya | 1 |
| Dev | 0 |

## Interview Questions

> [!question]- What makes a subquery correlated?
> It references a column from the outer query, so its result changes for each outer row and it can't be evaluated just once on its own.

> [!question]- Why can correlated subqueries be slow, and how do you fix it?
> They may execute once per outer row. Index the correlated columns, rewrite as a join against a pre-aggregated derived table, or use a window function such as `AVG(salary) OVER (PARTITION BY dept_id)`.

> [!question]- Rewrite 'salary above department average' without a correlated subquery.
> `SELECT name FROM (SELECT name, salary, AVG(salary) OVER (PARTITION BY dept_id) AS dept_avg FROM employees) t WHERE salary > dept_avg;` or join to `(SELECT dept_id, AVG(salary) avg_sal FROM employees GROUP BY dept_id)`.

---
[[dbms-111-exists-and-not-exists|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-113-contest-participation-rate|Next →]]

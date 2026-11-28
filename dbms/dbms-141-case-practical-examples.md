---
course: DBMS
kind: lesson
module: 11
module_name: "Functions (Math and Conditional)"
order: 141
title: "CASE Practical Examples"
difficulty: Core
tags: [dbms, dbms-module-11]
status: todo
---
# CASE Practical Examples

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Concept
> In real queries CASE does four jobs again and again: **labelling / bucketing** rows, **conditional aggregation** (counting or summing only rows that meet a condition, which turns rows into columns), **custom sort orders**, and **conditional updates** that change different rows in different ways in one statement.

## Key Points

- **Bucketing:** `CASE WHEN age < 18 THEN 'minor' ... END`, then `GROUP BY` the bucket.
- **Conditional count:** `SUM(CASE WHEN status = 'done' THEN 1 ELSE 0 END)`; in MySQL, `SUM(status = 'done')` also works because a comparison is 1/0.
- **Pivot:** one `SUM(CASE ...)` per output column turns category rows into columns.
- **Custom order:** `ORDER BY CASE priority WHEN 'high' THEN 1 WHEN 'medium' THEN 2 ELSE 3 END`.
- **Conditional update:** `UPDATE ... SET salary = CASE WHEN dept = 'IT' THEN salary * 1.10 ELSE salary * 1.05 END`.
- Ratios: `AVG(CASE WHEN cond THEN 1 ELSE 0 END)` gives the fraction of rows meeting `cond`.

## Example

**Pivot sales per quarter into columns:**
```sql
SELECT product,
       SUM(CASE WHEN quarter = 'Q1' THEN amount ELSE 0 END) AS q1,
       SUM(CASE WHEN quarter = 'Q2' THEN amount ELSE 0 END) AS q2,
       SUM(amount)                                          AS total
FROM sales
GROUP BY product;
```

| product | q1 | q2 | total |
|---|---|---|---|
| Laptop | 500 | 700 | 1200 |
| Phone | 300 | 0 | 300 |

**Custom sort:**
```sql
SELECT ticket_id, priority FROM tickets
ORDER BY CASE priority WHEN 'high' THEN 1 WHEN 'medium' THEN 2 ELSE 3 END, ticket_id;
```

## Interview Questions

> [!question]- How do you count rows that meet a condition inside a GROUP BY?
> `SUM(CASE WHEN condition THEN 1 ELSE 0 END)` or `COUNT(CASE WHEN condition THEN 1 END)` (COUNT ignores the NULLs produced when the condition fails).

> [!question]- How do you pivot rows into columns without a PIVOT keyword?
> Group by the row key and write one aggregate per output column, each wrapping a CASE that keeps only that column's category, e.g. `SUM(CASE WHEN quarter = 'Q1' THEN amount ELSE 0 END) AS q1`.

> [!question]- How do you sort by a custom order like high, medium, low?
> Map each value to a number in ORDER BY: `ORDER BY CASE priority WHEN 'high' THEN 1 WHEN 'medium' THEN 2 ELSE 3 END`.

---
[[dbms-140-case-basics|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-142-advanced-case-usage|Next →]]

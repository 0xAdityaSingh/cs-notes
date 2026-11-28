---
course: DBMS
kind: practice
module: 10
module_name: "Subqueries"
order: 123
title: "Find Quiet Students in All Exams"
difficulty: Core
tags: [dbms, dbms-module-10, sql-practice]
status: todo
---
# Find Quiet Students in All Exams

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Problem
> A **quiet student** took **at least one exam** and **never** scored the highest or the lowest score in any exam they took. Report the quiet students, ordered by `student_id`.
> - Students who took no exams are not quiet.

## Tables

**student**

| column | type | notes |
|---|---|---|
| student_id | INT | primary key |
| student_name | VARCHAR(30) |  |

**exam**

| column | type | notes |
|---|---|---|
| exam_id | INT | part of the key |
| student_id | INT | part of the key |
| score | INT |  |

## Example

**Input**

**student**

| student_id | student_name |
|---|---|
| 1 | Daniel |
| 2 | Jade |
| 3 | Stella |
| 4 | Jonathan |
| 5 | Will |

**exam**

| exam_id | student_id | score |
|---|---|---|
| 10 | 1 | 70 |
| 10 | 2 | 80 |
| 10 | 3 | 90 |
| 20 | 1 | 80 |
| 30 | 1 | 70 |
| 30 | 3 | 80 |
| 30 | 4 | 90 |
| 40 | 1 | 60 |
| 40 | 2 | 70 |
| 40 | 4 | 80 |

**Output**

| student_id | student_name |
|---|---|
| 2 | Jade |

## Hints

> [!tip]- Hint 1
> Compute each exam's highest and lowest score in a derived table.

> [!tip]- Hint 2
> Collect every student who ever hit an extreme; quiet students are those who took an exam but are **not** in that set.

## Approach

> [!note]- Approach
> The derived table holds `MAX` and `MIN` per exam. Joining it back to `exam` finds the students who ever scored an extreme (Daniel, Stella, Jonathan). The outer query keeps students who appear in `exam` at all, which excludes Will, and who are not in the extremes list. Only Jade remains.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT s.student_id, s.student_name
> FROM student s
> WHERE s.student_id IN (SELECT student_id FROM exam)
>   AND s.student_id NOT IN (
>       SELECT e.student_id
>       FROM exam e
>       JOIN (SELECT exam_id, MAX(score) AS hi, MIN(score) AS lo
>             FROM exam GROUP BY exam_id) m
>         ON m.exam_id = e.exam_id
>       WHERE e.score = m.hi OR e.score = m.lo
>   )
> ORDER BY s.student_id;
> ```

---
[[dbms-122-incomplete-employee-records|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-124-top-grade-per-student|Next →]]

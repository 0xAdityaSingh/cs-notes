---
course: DBMS
kind: practice
module: 10
module_name: "Subqueries"
order: 124
title: "Top Grade per Student"
difficulty: Core
tags: [dbms, dbms-module-10, sql-practice]
status: todo
---
# Top Grade per Student

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Problem
> For each student, find the course in which they got their **highest grade**. If there's a tie, pick the course with the **smallest `course_id`**.
> - Order by `student_id`.

## Tables

**enrollments**

| column | type | notes |
|---|---|---|
| student_id | INT | part of the key |
| course_id | INT | part of the key |
| grade | INT |  |

## Example

**Input**

**enrollments**

| student_id | course_id | grade |
|---|---|---|
| 2 | 2 | 95 |
| 2 | 3 | 95 |
| 1 | 1 | 90 |
| 1 | 2 | 99 |
| 3 | 1 | 80 |
| 3 | 2 | 75 |
| 3 | 3 | 82 |

**Output**

| student_id | course_id | grade |
|---|---|---|
| 1 | 2 | 99 |
| 2 | 2 | 95 |
| 3 | 3 | 82 |

## Hints

> [!tip]- Hint 1
> First keep only the rows where the grade equals that student's maximum grade.

> [!tip]- Hint 2
> If a student still has several rows (a tie), take `MIN(course_id)` per student.

## Approach

> [!note]- Approach
> The row-value `IN` filters enrollments to each student's top grade. Student 2 still has two rows (courses 2 and 3 at 95), so grouping by `student_id, grade` with `MIN(course_id)` keeps course 2.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT student_id, MIN(course_id) AS course_id, grade
> FROM enrollments
> WHERE (student_id, grade) IN (
>     SELECT student_id, MAX(grade)
>     FROM enrollments
>     GROUP BY student_id
> )
> GROUP BY student_id, grade
> ORDER BY student_id;
> ```

---
[[dbms-123-find-quiet-students-in-all-exams|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-125-swap-consecutive-seats|Next →]]

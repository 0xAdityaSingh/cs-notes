---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 91
title: "Students Enrolled in Courses"
difficulty: Basic
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Students Enrolled in Courses

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> A university stores students, courses and enrollments in three tables. Return the **student name** and **course title** for every valid enrollment.
> - Ignore enrollments that point to a student or course that doesn't exist.
> - Order the result by `name`, then `title`.

## Tables

**Students**

| column | type | notes |
|---|---|---|
| student_id | INT | primary key |
| name | VARCHAR(50) |  |

**Courses**

| column | type | notes |
|---|---|---|
| course_id | INT | primary key |
| title | VARCHAR(50) |  |

**Enrollments**

| column | type | notes |
|---|---|---|
| student_id | INT | references Students (not enforced) |
| course_id | INT | references Courses (not enforced) |

## Example

**Students**

| student_id | name |
|---|---|
| 1 | Asha |
| 2 | Ben |
| 3 | Chen |

**Courses**

| course_id | title |
|---|---|
| 10 | Databases |
| 20 | Networks |
| 30 | Compilers |

**Enrollments**

| student_id | course_id |
|---|---|
| 1 | 10 |
| 1 | 20 |
| 2 | 10 |
| 4 | 30 |
| 3 | 99 |

**Output**

| name | title |
|---|---|
| Asha | Databases |
| Asha | Networks |
| Ben | Databases |

Student 4 and course 99 don't exist, so those enrollments are dropped. Chen's only enrollment is to course 99, so Chen doesn't appear.

## Hints

> [!tip]- Hint 1
> You need data from all three tables. Which table connects students to courses?

> [!tip]- Hint 2
> Two **INNER JOIN**s drop enrollments whose student or course is missing, which is exactly what the problem asks.

## Approach

> [!note]- Approach
> `Enrollments` is the bridge table. Inner-join it to `Students` on `student_id` and to `Courses` on `course_id`. Rows with student 4 or course 99 find no match and disappear. Sort by name, then title.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT s.name, c.title
> FROM Enrollments e
> JOIN Students s ON s.student_id = e.student_id
> JOIN Courses  c ON c.course_id  = e.course_id
> ORDER BY s.name, c.title;
> ```

---
[[dbms-090-employees-earning-more-than-their-manager|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-092-sales-analysis|Next →]]

---
course: DBMS
kind: practice
module: 7
module_name: "Aggregation and Analysis"
order: 58
title: "Unique Subjects per Teacher"
difficulty: Basic
tags: [dbms, dbms-module-7, sql-practice]
status: todo
---
# Unique Subjects per Teacher

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 7: Aggregation and Analysis</span>

> [!abstract] Problem
> A teacher can teach the same subject in several departments. Return, for each teacher, the number of **unique subjects** they teach as `cnt`, in any order.

## Tables

**Teacher**

| column | type | notes |
|---|---|---|
| teacher_id | INT | |
| subject_id | INT | |
| dept_id | INT | (subject_id, dept_id) is unique per teacher |

## Example

**Input**

**Teacher**

| teacher_id | subject_id | dept_id |
|---|---|---|
| 1 | 2 | 3 |
| 1 | 2 | 4 |
| 1 | 3 | 3 |
| 2 | 1 | 1 |
| 2 | 2 | 1 |
| 2 | 3 | 1 |
| 2 | 4 | 1 |

**Output**

| teacher_id | cnt |
|---|---|
| 1 | 2 |
| 2 | 4 |

Teacher 1 teaches subject 2 in two departments; it counts once.

## Hints

> [!tip]- Hint 1
> `COUNT(*)` would count subject 2 twice for teacher 1.

> [!tip]- Hint 2
> Count unique values, not rows.

## Approach

> [!note]- Approach
> `GROUP BY teacher_id` with `COUNT(DISTINCT subject_id)`.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT teacher_id, COUNT(DISTINCT subject_id) AS cnt
> FROM Teacher
> GROUP BY teacher_id;
> ```

---
[[dbms-057-employee-work-time-summary|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-059-user-follower-count|Next →]]

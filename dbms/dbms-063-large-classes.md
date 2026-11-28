---
course: DBMS
kind: practice
module: 7
module_name: "Aggregation and Analysis"
order: 63
title: "Large Classes"
difficulty: Basic
tags: [dbms, dbms-module-7, sql-practice]
status: todo
---
# Large Classes

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 7: Aggregation and Analysis</span>

> [!abstract] Problem
> Return every class with **at least five different students**. The table may contain duplicate enrolment rows, which must not be counted twice.

## Tables

**Courses**

| column | type | notes |
|---|---|---|
| student | VARCHAR | |
| class | VARCHAR | |

## Example

**Input**

**Courses**

| student | class |
|---|---|
| A | Math |
| B | English |
| C | Math |
| D | Biology |
| E | Math |
| F | Computer |
| G | Math |
| H | Math |
| I | Math |
| A | Math |
| J | English |
| K | English |
| L | English |
| B | English |

**Output**

| class |
|---|
| Math |

English has five rows but only four different students (B is listed twice), so it doesn't qualify.

## Hints

> [!tip]- Hint 1
> Counting rows would let duplicates inflate a class.

> [!tip]- Hint 2
> Count distinct students per class and filter the groups.

## Approach

> [!note]- Approach
> `GROUP BY class HAVING COUNT(DISTINCT student) >= 5`.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT class
> FROM Courses
> GROUP BY class
> HAVING COUNT(DISTINCT student) >= 5;
> ```

---
[[dbms-062-frequent-actor-director-duos|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-064-email-duplicates|Next →]]

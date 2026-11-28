---
course: DBMS
kind: practice
module: 13
module_name: "Dates and Time"
order: 172
title: "Kid-Friendly Movies in Last Month"
difficulty: Basic
tags: [dbms, dbms-module-13, sql-practice]
status: todo
---
# Kid-Friendly Movies in Last Month

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 13: Dates and Time</span>

> [!abstract] Problem
> A streaming platform logs which content aired on which channel and when. List the **distinct titles** of **kid-friendly movies** that aired during **June 2020**.
>
> Return `title`, in any order.

## Tables

**TVProgram**

| column | type | notes |
|---|---|---|
| program_date | DATETIME | (program_date, content_id) is the primary key |
| content_id | INT | references Content |
| channel | VARCHAR | |

**Content**

| column | type | notes |
|---|---|---|
| content_id | INT | primary key |
| title | VARCHAR | |
| kids_content | ENUM('Y','N') | |
| content_type | VARCHAR | e.g. 'Movies', 'Series' |

## Example

**TVProgram**

| program_date | content_id | channel |
|---|---|---|
| 2020-06-10 08:00 | 1 | LC-Channel |
| 2020-05-11 12:00 | 2 | LA-Channel |
| 2020-05-12 12:00 | 3 | LA-Channel |
| 2020-05-13 14:00 | 4 | Kids Ch |
| 2020-06-18 14:00 | 4 | Kids Ch |
| 2020-07-15 16:00 | 5 | Kids Ch |

**Content**

| content_id | title | kids_content | content_type |
|---|---|---|---|
| 1 | Code Quest | N | Movies |
| 2 | Puzzle Pals | Y | Series |
| 3 | SQL Stories | N | Series |
| 4 | Jungle Jam | Y | Movies |
| 5 | Moon Dancer | Y | Movies |

**Output**

| title |
|---|
| Jungle Jam |

Code Quest aired in June but isn't for kids; Moon Dancer is a kids' movie but aired in July; Puzzle Pals is a series.

## Hints

> [!tip]- Hint 1
> Join the two tables on `content_id` and apply three filters: kids content, movie type, and the June 2020 date range.

> [!tip]- Hint 2
> A title can air several times in June: use `DISTINCT`.

## Approach

> [!note]- Approach
> Join `Content` to `TVProgram`, keep `kids_content = 'Y'` and `content_type = 'Movies'`, restrict `program_date` to `>= '2020-06-01' AND < '2020-07-01'`, and select `DISTINCT title`.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT DISTINCT c.title
> FROM Content c
> JOIN TVProgram t ON t.content_id = c.content_id
> WHERE c.kids_content = 'Y'
>   AND c.content_type = 'Movies'
>   AND t.program_date >= '2020-06-01'
>   AND t.program_date <  '2020-07-01';
> ```

---
[[dbms-171-latest-2020-login|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-173-warmer-days|Next →]]

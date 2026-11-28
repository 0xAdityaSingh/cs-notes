---
course: DBMS
kind: practice
module: 7
module_name: "Aggregation and Analysis"
order: 64
title: "Email Duplicates"
difficulty: Basic
tags: [dbms, dbms-module-7, sql-practice]
status: todo
---
# Email Duplicates

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 7: Aggregation and Analysis</span>

> [!abstract] Problem
> Return every email that appears **more than once** in `Person`. Each duplicated email should appear once in the output, in any order.

## Tables

**Person**

| column | type | notes |
|---|---|---|
| id | INT | primary key |
| email | VARCHAR | never NULL, lowercase |

## Example

**Input**

**Person**

| id | email |
|---|---|
| 1 | a@b.com |
| 2 | c@d.com |
| 3 | a@b.com |
| 4 | e@f.com |
| 5 | c@d.com |
| 6 | c@d.com |

**Output**

| email |
|---|
| a@b.com |
| c@d.com |

`c@d.com` appears three times but is listed once.

## Hints

> [!tip]- Hint 1
> Group the rows by email.

> [!tip]- Hint 2
> Keep only groups with more than one row.

## Approach

> [!note]- Approach
> `GROUP BY email HAVING COUNT(*) > 1`. A self join on equal emails with different ids also works, but needs DISTINCT and is slower.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT email
> FROM Person
> GROUP BY email
> HAVING COUNT(*) > 1;
> ```

---
[[dbms-063-large-classes|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-065-merging-query-results|Next →]]

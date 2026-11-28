---
course: DBMS
kind: practice
module: 11
module_name: "Functions (Math and Conditional)"
order: 148
title: "Query Quality Analysis"
difficulty: Basic
tags: [dbms, dbms-module-11, sql-practice]
status: todo
---
# Query Quality Analysis

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Problem
> Each row of `queries` is one search result returned for a query, with its position in the result list and a rating from 1 to 5. For each `query_name`, compute:
> - **quality**: the average of `rating / position`, rounded to 2 decimals;
> - **poor_query_percentage**: the percentage of results with `rating < 3`, rounded to 2 decimals.
>
> Return the result in any order.

## Tables

**queries**

| column | type | notes |
|---|---|---|
| query_name | VARCHAR | |
| result | VARCHAR | |
| position | INT | 1 to 500 |
| rating | INT | 1 to 5 |

The table may contain duplicate rows.

## Example

**queries**

| query_name | result | position | rating |
|---|---|---|---|
| Dog | Golden Retriever | 1 | 5 |
| Dog | German Shepherd | 2 | 5 |
| Dog | Mule | 200 | 1 |
| Cat | Shirazi | 5 | 2 |
| Cat | Siamese | 3 | 3 |
| Cat | Sphynx | 7 | 4 |

**Output**

| query_name | quality | poor_query_percentage |
|---|---|---|
| Dog | 2.50 | 33.33 |
| Cat | 0.66 | 33.33 |

Dog quality = (5/1 + 5/2 + 1/200) / 3 = 2.50; one of three Dog results has rating < 3.

## Hints

> [!tip]- Hint 1
> Both metrics are per query, so `GROUP BY query_name` and use `AVG`.

> [!tip]- Hint 2
> `AVG(rating / position)` gives quality. For the poor percentage, average a 1/0 flag: `AVG(CASE WHEN rating < 3 THEN 1 ELSE 0 END) * 100`. Use `1.0 *` to avoid integer division outside MySQL.

## Approach

> [!note]- Approach
> Group by `query_name`. Quality is the average of `rating / position`; the poor percentage is the average of a 0/1 flag for `rating < 3`, times 100. Round both to 2 decimals.
>
> MySQL's `/` already returns a decimal; multiplying by `1.0` keeps the same query correct in databases where int / int truncates.
>
> **Time:** O(n) with hash grouping.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT query_name,
>        ROUND(AVG(1.0 * rating / position), 2)                       AS quality,
>        ROUND(100.0 * AVG(CASE WHEN rating < 3 THEN 1 ELSE 0 END), 2) AS poor_query_percentage
> FROM queries
> GROUP BY query_name;
> ```

---
[[dbms-147-apples-vs-oranges|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-149-string-functions|Next →]]

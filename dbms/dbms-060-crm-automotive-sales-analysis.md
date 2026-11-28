---
course: DBMS
kind: practice
module: 7
module_name: "Aggregation and Analysis"
order: 60
title: "CRM Automotive Sales Analysis"
difficulty: Basic
tags: [dbms, dbms-module-7, sql-practice]
status: todo
---
# CRM Automotive Sales Analysis

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 7: Aggregation and Analysis</span>

> [!abstract] Problem
> A car dealership CRM logs every sale with the lead (customer) and the partner (salesperson) involved. A table may contain duplicate rows.
>
> For each `date_id` and `make_name`, return the number of **distinct leads** (`unique_leads`) and **distinct partners** (`unique_partners`), in any order.

## Tables

**DailySales**

| column | type | notes |
|---|---|---|
| date_id | DATE | |
| make_name | VARCHAR | lowercase brand name |
| lead_id | INT | |
| partner_id | INT | |

## Example

**Input**

**DailySales**

| date_id | make_name | lead_id | partner_id |
|---|---|---|---|
| 2020-12-08 | toyota | 0 | 1 |
| 2020-12-08 | toyota | 1 | 0 |
| 2020-12-08 | toyota | 1 | 2 |
| 2020-12-07 | toyota | 0 | 2 |
| 2020-12-07 | toyota | 0 | 1 |
| 2020-12-08 | honda | 1 | 2 |
| 2020-12-08 | honda | 2 | 1 |
| 2020-12-07 | honda | 0 | 1 |
| 2020-12-07 | honda | 1 | 2 |
| 2020-12-07 | honda | 2 | 1 |

**Output**

| date_id | make_name | unique_leads | unique_partners |
|---|---|---|---|
| 2020-12-08 | toyota | 2 | 3 |
| 2020-12-07 | toyota | 1 | 2 |
| 2020-12-08 | honda | 2 | 2 |
| 2020-12-07 | honda | 3 | 2 |

## Hints

> [!tip]- Hint 1
> The groups are (date, make) pairs.

> [!tip]- Hint 2
> Two separate `COUNT(DISTINCT ...)` aggregates can sit in the same SELECT.

## Approach

> [!note]- Approach
> `GROUP BY date_id, make_name` with `COUNT(DISTINCT lead_id)` and `COUNT(DISTINCT partner_id)`. DISTINCT also neutralises any duplicate rows.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT date_id, make_name,
>        COUNT(DISTINCT lead_id)    AS unique_leads,
>        COUNT(DISTINCT partner_id) AS unique_partners
> FROM DailySales
> GROUP BY date_id, make_name;
> ```

---
[[dbms-059-user-follower-count|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-061-highest-order-placing-customer|Next →]]

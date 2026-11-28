---
course: DBMS
kind: practice
module: 6
module_name: "Querying Essentials"
order: 40
title: "Big Countries"
difficulty: Basic
tags: [dbms, dbms-module-6, sql-practice]
status: todo
---
# Big Countries

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 6: Querying Essentials</span>

> [!abstract] Problem
> A country is **big** if its area is **at least 3,000,000 km²** or its population is **at least 25,000,000**.
>
> Return the `name`, `population` and `area` of every big country, in any order.

## Tables

**World**

| column | type | notes |
|---|---|---|
| name | VARCHAR | primary key |
| continent | VARCHAR | |
| area | INT | km² |
| population | INT | |
| gdp | BIGINT | |

## Example

**Input**

**World**

| name | continent | area | population | gdp |
|---|---|---|---|---|
| Afghanistan | Asia | 652230 | 25500100 | 20343000 |
| Albania | Europe | 28748 | 2831741 | 12960000 |
| Algeria | Africa | 2381741 | 37100000 | 188681000 |
| Andorra | Europe | 468 | 78115 | 3712000 |
| Angola | Africa | 1246700 | 20609294 | 100990000 |
| Testland | Oceania | 3000000 | 1000 | 5000 |

**Output**

| name | population | area |
|---|---|---|
| Afghanistan | 25500100 | 652230 |
| Algeria | 37100000 | 2381741 |
| Testland | 1000 | 3000000 |

Testland has exactly 3,000,000 km², which counts ("at least").

## Hints

> [!tip]- Hint 1
> Two conditions, and a country qualifies if **either** holds.

> [!tip]- Hint 2
> Watch the boundary: "at least" means `>=`, not `>`.

## Approach

> [!note]- Approach
> Filter with `WHERE area >= 3000000 OR population >= 25000000` and select the three columns. A `UNION` of two single-condition queries also works and can use two separate indexes, but plain `OR` is simpler here.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT name, population, area
> FROM World
> WHERE area >= 3000000
>    OR population >= 25000000;
> ```

---
[[dbms-039-distinct-and-as-aliases|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-041-profitable-customers-in-2021|Next →]]

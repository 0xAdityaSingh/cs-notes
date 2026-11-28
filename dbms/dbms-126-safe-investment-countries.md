---
course: DBMS
kind: practice
module: 10
module_name: "Subqueries"
order: 126
title: "Safe Investment Countries"
difficulty: Core
tags: [dbms, dbms-module-10, sql-practice]
status: todo
---
# Safe Investment Countries

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Problem
> A telecom company wants to invest in countries where the **average call duration is strictly greater than the global average** call duration.
> - The country of a person is given by the first 3 characters of their `phone_number` (the country code).
> - A call counts towards **both** the caller's and the callee's country.
> - Return the qualifying country names in any order.

## Tables

**person**

| column | type | notes |
|---|---|---|
| id | INT | primary key |
| name | VARCHAR(30) |  |
| phone_number | VARCHAR(11) | format 'xxx-yyyyyyy', xxx = country code |

**country**

| column | type | notes |
|---|---|---|
| name | VARCHAR(30) |  |
| country_code | VARCHAR(3) | primary key |

**calls**

| column | type | notes |
|---|---|---|
| caller_id | INT | references person.id |
| callee_id | INT | references person.id |
| duration | INT |  |

## Example

**Input**

**person**

| id | name | phone_number |
|---|---|---|
| 3 | Jonathan | 051-1234567 |
| 12 | Elvis | 051-7654321 |
| 1 | Moncef | 212-1234567 |
| 2 | Maroua | 212-6523651 |
| 7 | Meir | 972-1234567 |
| 9 | Rachel | 972-0011100 |

**country**

| name | country_code |
|---|---|
| Peru | 051 |
| Israel | 972 |
| Morocco | 212 |
| Germany | 049 |
| Ethiopia | 251 |

**calls**

| caller_id | callee_id | duration |
|---|---|---|
| 1 | 9 | 33 |
| 2 | 9 | 4 |
| 1 | 2 | 59 |
| 3 | 12 | 102 |
| 3 | 12 | 330 |
| 12 | 3 | 5 |
| 7 | 9 | 13 |
| 7 | 1 | 3 |
| 9 | 7 | 1 |
| 1 | 7 | 7 |

**Output**

| country |
|---|
| Peru |

## Hints

> [!tip]- Hint 1
> Map each person to a country with `SUBSTRING(phone_number, 1, 3) = country_code`.

> [!tip]- Hint 2
> Join calls on `p.id IN (caller_id, callee_id)` so each call is attributed to both sides, then compare each country's `AVG(duration)` with `(SELECT AVG(duration) FROM calls)`.

## Approach

> [!note]- Approach
> Joining `person` to `calls` with `p.id IN (caller_id, callee_id)` produces one row per (call, participant). A call between two people in the same country therefore counts twice for that country, which is intended. Grouping by country gives its average. `HAVING` compares it with the global average, a scalar subquery over `calls` that counts each call once.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT c.name AS country
> FROM person p
> JOIN country c ON SUBSTRING(p.phone_number, 1, 3) = c.country_code
> JOIN calls ca ON p.id IN (ca.caller_id, ca.callee_id)
> GROUP BY c.name
> HAVING AVG(ca.duration) > (SELECT AVG(duration) FROM calls);
> ```

---
[[dbms-125-swap-consecutive-seats|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-127-tennis-grand-slam-winners|Next →]]

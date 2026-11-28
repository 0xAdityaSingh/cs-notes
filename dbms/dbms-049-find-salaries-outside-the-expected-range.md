---
course: DBMS
kind: practice
module: 6
module_name: "Querying Essentials"
order: 49
title: "Find Salaries Outside the Expected Range"
difficulty: Basic
tags: [dbms, dbms-module-6, sql-practice]
status: todo
---
# Find Salaries Outside the Expected Range

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 6: Querying Essentials</span>

> [!abstract] Problem
> HR expects every salary to lie between **30,000 and 80,000 inclusive**. Return the employees whose salary is **outside** that range. Employees with an unknown (NULL) salary should **not** be reported.

## Tables

**Employees**

| column | type | notes |
|---|---|---|
| emp_id | INT | primary key |
| name | VARCHAR | |
| salary | INT | may be NULL |

## Example

**Input**

**Employees**

| emp_id | name | salary |
|---|---|---|
| 1 | Arun | 25000 |
| 2 | Bela | 30000 |
| 3 | Chris | 80000 |
| 4 | Devi | 80001 |
| 5 | Ekam | NULL |
| 6 | Faiz | 55000 |

**Output**

| emp_id | name | salary |
|---|---|---|
| 1 | Arun | 25000 |
| 4 | Devi | 80001 |

Bela (30,000) and Chris (80,000) sit exactly on the bounds, so they're inside the range.

## Hints

> [!tip]- Hint 1
> `BETWEEN` is inclusive, so `NOT BETWEEN` is exactly "strictly outside".

> [!tip]- Hint 2
> Check what `NOT BETWEEN` does with a NULL salary; is that what the problem wants?

## Approach

> [!note]- Approach
> `WHERE salary NOT BETWEEN 30000 AND 80000`. NULL salaries make the predicate UNKNOWN, so they're excluded automatically, which matches the requirement.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT emp_id, name, salary
> FROM Employees
> WHERE salary NOT BETWEEN 30000 AND 80000;
> ```

---
[[dbms-048-find-records-excluding-a-given-set-of-values|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-050-non-referred-customers|Next →]]

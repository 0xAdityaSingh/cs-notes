---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 103
title: "Visitors Without Transactions"
difficulty: Basic
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Visitors Without Transactions

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> Some customers visit the mall without buying anything. Find the customers who made visits **without any transaction**, and how many such visits each made.

## Tables

**Visits**

| column | type | notes |
|---|---|---|
| visit_id | INT | primary key |
| customer_id | INT |  |

**Transactions**

| column | type | notes |
|---|---|---|
| transaction_id | INT | primary key |
| visit_id | INT | references Visits |
| amount | INT |  |

## Example

**Visits**

| visit_id | customer_id |
|---|---|
| 1 | 23 |
| 2 | 9 |
| 4 | 30 |
| 5 | 54 |
| 6 | 96 |
| 7 | 54 |
| 8 | 54 |

**Transactions**

| transaction_id | visit_id | amount |
|---|---|---|
| 2 | 5 | 310 |
| 3 | 5 | 300 |
| 9 | 5 | 200 |
| 12 | 1 | 910 |
| 13 | 2 | 970 |

**Output**

| customer_id | count_no_trans |
|---|---|
| 30 | 1 |
| 96 | 1 |
| 54 | 2 |

Customer 54 had three visits: visit 5 had purchases, visits 7 and 8 didn't.

## Hints

> [!tip]- Hint 1
> Find the **visits** with no transaction first, then count them per customer.

> [!tip]- Hint 2
> `LEFT JOIN Transactions` and keep rows where `t.transaction_id IS NULL`, then `GROUP BY customer_id`.

## Approach

> [!note]- Approach
> An anti-join on visits finds the visits without transactions (4, 6, 7, 8). Grouping those by `customer_id` and counting gives the answer. Visit 5 has three transactions, but that doesn't matter: it's a visit **with** transactions.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT v.customer_id, COUNT(*) AS count_no_trans
> FROM Visits v
> LEFT JOIN Transactions t ON t.visit_id = v.visit_id
> WHERE t.transaction_id IS NULL
> GROUP BY v.customer_id;
> ```

---
[[dbms-102-available-seat-streaks|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-104-a-b-buyers-without-c|Next →]]

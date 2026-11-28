---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 106
title: "Updated Bank Balances"
difficulty: Basic
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Updated Bank Balances

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> Every account starts at balance 0 and changes only through its transactions (positive = deposit, negative = withdrawal). Report the `name` and `balance` of users whose balance is **greater than 10000**.

## Tables

**Users**

| column | type | notes |
|---|---|---|
| account | INT | primary key |
| name | VARCHAR(30) |  |

**Transactions**

| column | type | notes |
|---|---|---|
| trans_id | INT | primary key |
| account | INT | references Users |
| amount | INT |  |
| transacted_on | DATE |  |

## Example

**Users**

| account | name |
|---|---|
| 900001 | Alice |
| 900002 | Bob |
| 900003 | Charlie |

**Transactions**

| trans_id | account | amount | transacted_on |
|---|---|---|---|
| 1 | 900001 | 7000 | 2020-08-01 |
| 2 | 900001 | 7000 | 2020-09-01 |
| 3 | 900001 | -3000 | 2020-09-02 |
| 4 | 900002 | 1000 | 2020-09-12 |
| 5 | 900003 | 6000 | 2020-08-07 |
| 6 | 900003 | 6000 | 2020-09-07 |
| 7 | 900003 | -4000 | 2020-09-11 |

**Output**

| name | balance |
|---|---|
| Alice | 11000 |

Alice: 7000 + 7000 − 3000 = 11000. Bob: 1000. Charlie: 6000 + 6000 − 4000 = 8000.

## Hints

> [!tip]- Hint 1
> The balance is the **sum** of an account's transaction amounts.

> [!tip]- Hint 2
> Filter on the aggregated balance with `HAVING`, not `WHERE`: `WHERE` runs before the sum exists.

## Approach

> [!note]- Approach
> Join `Users` to `Transactions` on `account`, group by account (and name), sum `amount`, and keep groups with `HAVING SUM(amount) > 10000`.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT u.name, SUM(t.amount) AS balance
> FROM Users u
> JOIN Transactions t ON t.account = u.account
> GROUP BY u.account, u.name
> HAVING SUM(t.amount) > 10000;
> ```

---
[[dbms-105-product-selling-price-report|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-107-most-frequent-travellers|Next →]]

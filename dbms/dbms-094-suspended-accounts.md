---
course: DBMS
kind: practice
module: 9
module_name: "SQL Joins"
order: 94
title: "Suspended Accounts"
difficulty: Core
tags: [dbms, dbms-module-9, sql-practice]
status: todo
---
# Suspended Accounts

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Problem
> An account is **suspended** if its total income (`type = 'Creditor'`) in a calendar month exceeds its `max_income` for **two or more consecutive months**. Report the `account_id` of every suspended account.

## Tables

**Accounts**

| column | type | notes |
|---|---|---|
| account_id | INT | primary key |
| max_income | INT |  |

**Transactions**

| column | type | notes |
|---|---|---|
| transaction_id | INT | primary key |
| account_id | INT | references Accounts |
| type | VARCHAR(10) | 'Creditor' (income) or 'Debtor' (spending) |
| amount | INT |  |
| day | DATE |  |

## Example

**Accounts**

| account_id | max_income |
|---|---|
| 3 | 21000 |
| 4 | 10400 |

**Transactions**

| transaction_id | account_id | type | amount | day |
|---|---|---|---|---|
| 2 | 3 | Creditor | 107100 | 2021-06-02 |
| 4 | 4 | Creditor | 10400 | 2021-06-20 |
| 11 | 4 | Debtor | 58800 | 2021-07-23 |
| 1 | 4 | Creditor | 49300 | 2021-05-03 |
| 15 | 3 | Debtor | 75500 | 2021-05-23 |
| 10 | 3 | Creditor | 102100 | 2021-06-15 |
| 14 | 3 | Creditor | 55300 | 2021-06-26 |
| 8 | 3 | Creditor | 64900 | 2021-07-17 |
| 9 | 4 | Creditor | 10400 | 2021-05-21 |

**Output**

| account_id |
|---|
| 3 |

Account 3 earned 264,500 in June and 64,900 in July, both above 21,000. Account 4 exceeded 10,400 in May (59,700) but earned exactly 10,400 in June, which doesn't **exceed** the limit, so its bad months aren't consecutive.

## Hints

> [!tip]- Hint 1
> First build one row per (account, month) where that month's income exceeds `max_income`.

> [!tip]- Hint 2
> Then **self-join** that result: an account is suspended if it has two such months that are exactly one month apart.

## Approach

> [!note]- Approach
> 1. In a CTE, sum creditor amounts per account and month (`DATE_FORMAT(day, '%Y%m')`), joined to `Accounts` so `HAVING SUM(amount) > max_income` can compare.
> 2. Self-join the CTE on the same account where `PERIOD_DIFF(m2.ym, m1.ym) = 1`, i.e. the next month. `PERIOD_DIFF` handles the December → January wrap.
> 3. `DISTINCT` because an account with three bad months in a row matches twice.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> WITH bad_months AS (
>     SELECT t.account_id, DATE_FORMAT(t.day, '%Y%m') AS ym
>     FROM Transactions t
>     JOIN Accounts a ON a.account_id = t.account_id
>     WHERE t.type = 'Creditor'
>     GROUP BY t.account_id, DATE_FORMAT(t.day, '%Y%m'), a.max_income
>     HAVING SUM(t.amount) > a.max_income
> )
> SELECT DISTINCT m1.account_id
> FROM bad_months m1
> JOIN bad_months m2
>   ON m2.account_id = m1.account_id
>  AND PERIOD_DIFF(m2.ym, m1.ym) = 1;
> ```

---
[[dbms-093-minimum-distance-between-points|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-095-find-team-size-for-each-employee|Next →]]

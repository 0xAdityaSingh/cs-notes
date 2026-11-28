---
course: DBMS
kind: practice
module: 10
module_name: "Subqueries"
order: 130
title: "Boolean Expression Evaluator"
difficulty: Core
tags: [dbms, dbms-module-10, sql-practice]
status: todo
---
# Boolean Expression Evaluator

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 10: Subqueries</span>

> [!abstract] Problem
> `variables` stores integer variables, and each row of `expressions` is a comparison `left_operand operator right_operand`, where the operands are variable names and the operator is `<`, `>` or `=`. Evaluate every expression and report its value as the string `'true'` or `'false'`.

## Tables

**variables**

| column | type | notes |
|---|---|---|
| name | VARCHAR(10) | primary key |
| value | INT |  |

**expressions**

| column | type | notes |
|---|---|---|
| left_operand | VARCHAR(10) |  |
| operator | VARCHAR(1) | one of '<', '>', '=' |
| right_operand | VARCHAR(10) |  |

## Example

**Input**

**variables**

| name | value |
|---|---|
| x | 66 |
| y | 77 |

**expressions**

| left_operand | operator | right_operand |
|---|---|---|
| x | > | y |
| x | < | y |
| x | = | y |
| y | > | x |
| y | < | x |
| x | = | x |

**Output**

| left_operand | operator | right_operand | value |
|---|---|---|---|
| x | > | y | false |
| x | < | y | true |
| x | = | y | false |
| y | > | x | true |
| y | < | x | false |
| x | = | x | true |

## Hints

> [!tip]- Hint 1
> Look up each operand's value with a scalar subquery on `variables`.

> [!tip]- Hint 2
> Then one `CASE` checks the operator and the corresponding comparison together.

## Approach

> [!note]- Approach
> A derived table attaches the left and right values to each expression using two scalar subqueries. The outer `CASE` returns `'true'` when the operator matches the actual comparison of those values, and `'false'` otherwise.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT left_operand, operator, right_operand,
>        CASE
>          WHEN (operator = '>' AND lv > rv)
>            OR (operator = '<' AND lv < rv)
>            OR (operator = '=' AND lv = rv) THEN 'true'
>          ELSE 'false'
>        END AS value
> FROM (
>     SELECT e.*,
>            (SELECT value FROM variables WHERE name = e.left_operand)  AS lv,
>            (SELECT value FROM variables WHERE name = e.right_operand) AS rv
>     FROM expressions e
> ) AS t;
> ```

---
[[dbms-129-order-count-per-customer|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-131-immediate-first-orders-percentage|Next →]]

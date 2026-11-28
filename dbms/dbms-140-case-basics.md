---
course: DBMS
kind: lesson
module: 11
module_name: "Functions (Math and Conditional)"
order: 140
title: "CASE Basics"
difficulty: Basic
tags: [dbms, dbms-module-11]
status: todo
---
# CASE Basics

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Concept
> A **simple CASE** compares one expression against a list of values (`CASE status WHEN 'P' THEN ...`). A **searched CASE** evaluates an independent boolean condition in each branch (`CASE WHEN amount > 1000 THEN ...`). The simple form is shorter for equality lookups; the searched form handles ranges, NULL checks and multi-column logic.

## Key Points

- Simple: `CASE expr WHEN value THEN result ... [ELSE result] END`, which uses equality only.
- Searched: `CASE WHEN condition THEN result ... [ELSE result] END`, so any boolean expression is allowed.
- A simple CASE can't match NULL: `CASE x WHEN NULL` compares `x = NULL`, which is never TRUE. Use `CASE WHEN x IS NULL`.
- Always add an `ELSE` unless NULL is really the right fallback.
- Close every CASE with `END`, and give the result column an alias.
- Keep branches the same type; mixing numbers and strings forces conversions.

## Example

```sql
SELECT order_id, status, amount,
       CASE status WHEN 'P' THEN 'Pending'
                   WHEN 'S' THEN 'Shipped'
                   WHEN 'D' THEN 'Delivered'
                   ELSE 'Unknown' END               AS status_text,  -- simple CASE
       CASE WHEN amount IS NULL THEN 'no amount'
            WHEN amount >= 1000 THEN 'large'
            ELSE 'small' END                        AS size          -- searched CASE
FROM orders;
```

| order_id | status | amount | status_text | size |
|---|---|---|---|---|
| 1 | P | 250 | Pending | small |
| 2 | D | 1800 | Delivered | large |
| 3 | X | NULL | Unknown | no amount |

## Interview Questions

> [!question]- Simple CASE vs searched CASE?
> A simple CASE compares one expression for equality against listed values. A searched CASE evaluates a full boolean condition in each WHEN, so it supports ranges, NULL tests and combined conditions.

> [!question]- Why doesn't `CASE col WHEN NULL THEN 'missing' END` work?
> A simple CASE tests `col = NULL`, which is UNKNOWN, never TRUE. Use the searched form `CASE WHEN col IS NULL THEN 'missing' END`.

> [!question]- Is CASE a statement or an expression?
> An expression: it returns a single value, so it can be used anywhere a value is allowed (SELECT list, WHERE, ORDER BY, GROUP BY, SET).

---
[[dbms-139-case-conditional-logic|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-141-case-practical-examples|Next →]]

---
course: DBMS
kind: lesson
module: 11
module_name: "Functions (Math and Conditional)"
order: 134
title: "Numeric and NULL Functions"
difficulty: Core
tags: [dbms, dbms-module-11]
status: todo
---
# Numeric and NULL Functions

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Concept
> SQL gives you **scalar functions** that work on one value per row. The two groups you'll use constantly are **numeric functions** (rounding, absolute value, remainders, powers) and **NULL functions**, which replace or create NULLs (`IFNULL`, `COALESCE`, `NULLIF`). They appear in `SELECT`, `WHERE`, `ORDER BY`, `UPDATE`, anywhere an expression is allowed.

## Key Points

- **Rounding:** `ROUND(x, d)` rounds, `TRUNCATE(x, d)` chops digits, `CEIL(x)` rounds up, `FLOOR(x)` rounds down.
- **Sign and size:** `ABS(x)`, `SIGN(x)` (-1, 0 or 1), `MOD(a, b)` or `a % b` (remainder takes the sign of `a`).
- **Powers:** `POWER(x, y)`, `SQRT(x)`, `EXP(x)`, `LN(x)`, `LOG10(x)`.
- **NULL replacement:** `IFNULL(x, alt)` (two arguments), `COALESCE(a, b, c, ...)` (first non-NULL, standard SQL).
- **NULL creation:** `NULLIF(a, b)` returns NULL when `a = b`, else `a`. The classic use is guarding division by zero.
- Almost every function returns **NULL if an input is NULL**, so NULLs spread through arithmetic.
- In MySQL, dividing by zero returns NULL with a warning in a `SELECT` (and errors in strict-mode `INSERT`/`UPDATE`).

## Example

```sql
SELECT ROUND(7.456, 1)     AS r,      -- 7.5
       TRUNCATE(7.456, 1)  AS t,      -- 7.4
       CEIL(7.1)           AS c,      -- 8
       FLOOR(-7.1)         AS f,      -- -8
       ABS(-12)            AS a,      -- 12
       MOD(-10, 3)         AS m,      -- -1
       IFNULL(NULL, 0)     AS i,      -- 0
       COALESCE(NULL, NULL, 'x') AS co, -- 'x'
       100 / NULLIF(0, 0)  AS safe;   -- NULL instead of a division error
```

| r | t | c | f | a | m | i | co | safe |
|---|---|---|---|---|---|---|---|---|
| 7.5 | 7.4 | 8 | -8 | 12 | -1 | 0 | x | NULL |

## Interview Questions

> [!question]- What's the difference between ROUND and TRUNCATE?
> ROUND rounds to the nearest value at the given precision (`ROUND(7.456, 1)` = 7.5). TRUNCATE just cuts off the extra digits (`TRUNCATE(7.456, 1)` = 7.4).

> [!question]- How do you avoid division by zero in SQL?
> Wrap the divisor in `NULLIF(divisor, 0)`. When the divisor is 0 it becomes NULL, so the division returns NULL instead of failing; wrap the result in `IFNULL(..., 0)` if you need a number.

> [!question]- IFNULL vs COALESCE?
> IFNULL (MySQL) takes exactly two arguments. COALESCE is standard SQL, takes any number of arguments and returns the first non-NULL one, so it's portable across databases.

---
[[dbms-133-orphan-employees|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-135-round-and-abs|Next →]]

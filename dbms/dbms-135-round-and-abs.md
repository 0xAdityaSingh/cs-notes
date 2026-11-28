---
course: DBMS
kind: lesson
module: 11
module_name: "Functions (Math and Conditional)"
order: 135
title: "ROUND() and ABS()"
difficulty: Basic
tags: [dbms, dbms-module-11]
status: todo
---
# ROUND() and ABS()

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Concept
> `ROUND(x, d)` rounds a number to `d` decimal places (default 0). A **negative** `d` rounds to the left of the decimal point (tens, hundreds). `ABS(x)` returns the absolute value, which is handy for differences and distances where only the size matters.

## Key Points

- `ROUND(x)` rounds to an integer; `ROUND(x, 2)` to 2 decimals; `ROUND(x, -2)` to the nearest hundred.
- For **exact** values (`DECIMAL`, integers) MySQL rounds **half away from zero**: `ROUND(2.5)` = 3, `ROUND(-2.5)` = -3.
- For **approximate** values (`FLOAT`, `DOUBLE`) the result follows the C library, usually **round half to even**, and binary storage can make `2.675` round down.
- Store money as `DECIMAL`, not `FLOAT`, so rounding is predictable.
- `ABS(x)` turns negatives positive: `ABS(-7)` = 7; `ABS(NULL)` = NULL.
- Use `ABS(a - b)` for "how far apart" questions (price change size, distance on a line).

## Example

```sql
SELECT product, old_price, new_price,
       ROUND(new_price - old_price, 1)            AS change_1dp,
       ABS(new_price - old_price)                 AS change_size,
       ROUND(100 * (new_price - old_price) / old_price, 2) AS pct_change
FROM price_history;
```

| product | old_price | new_price | change_1dp | change_size | pct_change |
|---|---|---|---|---|---|
| Pen | 10.00 | 12.50 | 2.5 | 2.50 | 25.00 |
| Book | 250.00 | 199.99 | -50.0 | 50.01 | -20.00 |

`ROUND(1234.567, -2)` returns **1200**, and `ROUND(1250, -2)` returns **1300** (half away from zero).

## Interview Questions

> [!question]- What does ROUND(1234.567, -2) return in MySQL?
> 1200: a negative precision rounds to the left of the decimal point, here to the nearest hundred.

> [!question]- Why can ROUND give surprising results on FLOAT columns?
> FLOAT and DOUBLE store binary approximations, so a value like 2.675 may really be 2.67499999..., and rounding follows the C library's rules. DECIMAL stores exact values and rounds half away from zero.

> [!question]- How would you find the absolute difference between two columns?
> `ABS(col_a - col_b)`. It returns the size of the difference regardless of which value is larger.

---
[[dbms-134-numeric-and-null-functions|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-136-greatest-least-and-if-null|Next →]]

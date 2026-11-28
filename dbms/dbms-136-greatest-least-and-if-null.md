---
course: DBMS
kind: lesson
module: 11
module_name: "Functions (Math and Conditional)"
order: 136
title: "GREATEST(), LEAST(), and IF NULL()"
difficulty: Basic
tags: [dbms, dbms-module-11]
status: todo
---
# GREATEST(), LEAST(), and IF NULL()

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Concept
> `GREATEST(a, b, ...)` returns the **largest** of its arguments and `LEAST(a, b, ...)` the **smallest**, comparing values **across columns in the same row** (unlike `MAX`/`MIN`, which aggregate down a column). `IFNULL(x, alt)` returns `x` unless it's NULL, in which case it returns `alt`.

## Key Points

- `GREATEST(3, 7, 5)` = 7; `LEAST(3, 7, 5)` = 3.
- **If any argument is NULL, GREATEST and LEAST return NULL** in MySQL. Wrap nullable columns: `GREATEST(IFNULL(a, 0), IFNULL(b, 0))`.
- `MAX(col)` works across rows; `GREATEST(col1, col2)` works across columns.
- Clamp a value into a range: `LEAST(GREATEST(x, 0), 100)` keeps `x` between 0 and 100.
- Normalise unordered pairs: `LEAST(a, b), GREATEST(a, b)` makes (2, 1) and (1, 2) the same pair.
- `IFNULL` is MySQL's two-argument shortcut; `COALESCE` is the standard version.

## Example

```sql
SELECT student, q1, q2, q3,
       GREATEST(q1, q2, q3)                                AS best,
       GREATEST(IFNULL(q1, 0), IFNULL(q2, 0), IFNULL(q3, 0)) AS best_safe,
       LEAST(GREATEST(q1 + 5, 0), 100)                     AS q1_bonus_capped
FROM scores;
```

| student | q1 | q2 | q3 | best | best_safe | q1_bonus_capped |
|---|---|---|---|---|---|---|
| Asha | 80 | 92 | 75 | 92 | 92 | 85 |
| Ravi | 98 | NULL | 60 | NULL | 98 | 100 |

## Interview Questions

> [!question]- GREATEST vs MAX?
> GREATEST compares several values within one row (across columns). MAX is an aggregate that finds the largest value of one column across many rows.

> [!question]- What does GREATEST(5, NULL, 9) return in MySQL?
> NULL. Any NULL argument makes GREATEST and LEAST return NULL, so replace NULLs first with IFNULL or COALESCE.

> [!question]- How do you treat (a, b) and (b, a) as the same pair?
> Select `LEAST(a, b)` and `GREATEST(a, b)`: both orderings produce the same normalised pair, which you can then group by.

---
[[dbms-135-round-and-abs|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-137-null-handling-in-sql-is-null-is-not-null-if-null-and-coalesce|Next →]]

---
course: DBMS
kind: lesson
module: 2
module_name: "Core Foundations"
order: 14
title: "NULL vs 0 vs Empty String"
difficulty: Core
tags: [dbms, dbms-module-2]
status: todo
---
# NULL vs 0 vs Empty String

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 2: Core Foundations</span>

> [!abstract] Concept
> `NULL` means **unknown or missing**: it's not a value at all. `0` is a known number and `''` (empty string) is a known string with no characters. They behave very differently: any comparison with `NULL` gives `UNKNOWN`, and aggregate functions ignore `NULL`s.

## Key Points

- Test for NULL with `IS NULL` / `IS NOT NULL`, never `= NULL`.
- `NULL = NULL` is `UNKNOWN`, not `TRUE`; `WHERE` keeps only `TRUE` rows.
- Arithmetic with NULL gives NULL: `NULL + 100 = NULL`.
- `COUNT(*)` counts rows; `COUNT(col)` skips NULLs; `SUM`/`AVG` ignore NULLs.
- `IFNULL(x, 0)` / `COALESCE(x, 0)` replace NULL with a default.
- Use NULL for 'unknown', 0 for 'known to be zero', '' for 'known to be empty'.

## Example

```sql
CREATE TABLE t (id INT, bonus INT, note VARCHAR(20));
INSERT INTO t VALUES (1, NULL, NULL), (2, 0, ''), (3, 500, 'paid');

SELECT COUNT(*), COUNT(bonus), COUNT(note), SUM(bonus), AVG(bonus) FROM t;
```

| COUNT(*) | COUNT(bonus) | COUNT(note) | SUM(bonus) | AVG(bonus) |
|---|---|---|---|---|
| 3 | 2 | 2 | 500 | 250.0000 |

The average is 500 / 2 = 250, **not** 500 / 3, because the NULL row is ignored.

```sql
SELECT id FROM t WHERE bonus = 0;       -- 2
SELECT id FROM t WHERE bonus IS NULL;   -- 1
SELECT id FROM t WHERE note = '';       -- 2
SELECT id, bonus + 100 FROM t;          -- (1, NULL), (2, 100), (3, 600)
```

## Interview Questions

> [!question]- Why does `WHERE col = NULL` return no rows?
> Any comparison with NULL evaluates to UNKNOWN, and WHERE only keeps rows where the condition is TRUE. Use IS NULL instead.

> [!question]- How do COUNT(*) and COUNT(col) differ?
> COUNT(*) counts all rows; COUNT(col) counts only rows where col is not NULL.

> [!question]- What does AVG return for values 100, NULL, 200?
> 150, because AVG ignores NULL and averages over two values. Use AVG(COALESCE(col, 0)) to treat NULL as 0 (giving 100).

---
[[dbms-013-constraints-in-sql|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-015-ddl-vs-dml|Next →]]

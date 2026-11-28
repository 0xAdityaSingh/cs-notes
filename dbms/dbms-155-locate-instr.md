---
course: DBMS
kind: lesson
module: 11
module_name: "Functions (Math and Conditional)"
order: 155
title: "LOCATE() / INSTR()"
difficulty: Basic
tags: [dbms, dbms-module-11]
status: todo
---
# LOCATE() / INSTR()

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Concept
> `LOCATE(substr, str [, pos])` and `INSTR(str, substr)` return the **1-based position** of the first occurrence of `substr` in `str`, or **0** if it isn't found. They do the same thing, but the **argument order is reversed**, which is a classic source of bugs. `LOCATE` can also start searching from a given position.

## Key Points

- `LOCATE('an', 'banana')` = 2; `INSTR('banana', 'an')` = 2.
- `LOCATE('an', 'banana', 3)` = 4: the search starts at position 3.
- Not found → **0**, not NULL. Any NULL argument → NULL.
- `POSITION('an' IN 'banana')` is the standard-SQL spelling of `LOCATE`.
- Matching follows the collation, so with a `_ci` collation the search is case-insensitive.
- Pair with SUBSTRING to cut text around a marker: `SUBSTRING(s, LOCATE(':', s) + 1)`.
- `LOCATE(x, s) > 0` works as a "contains" test, like `LIKE '%x%'`.

## Example

```sql
SELECT log_line,
       LOCATE('ERROR', log_line)                      AS pos,
       INSTR(log_line, 'ERROR')                       AS same_pos,
       LOCATE(':', log_line, LOCATE(':', log_line) + 1) AS second_colon
FROM logs;
```

| log_line | pos | same_pos | second_colon |
|---|---|---|---|
| 10:42:07 ERROR disk full | 10 | 10 | 6 |
| 10:43:15 INFO started | 0 | 0 | 6 |

## Interview Questions

> [!question]- LOCATE vs INSTR?
> Both return the 1-based position of a substring, or 0 if absent. LOCATE takes (substring, string[, start]); INSTR takes (string, substring), the reverse order, and has no start argument.

> [!question]- What do they return when the substring isn't found?
> 0. They return NULL only if an argument is NULL.

> [!question]- How do you find the second occurrence of a character?
> Start the search after the first one: `LOCATE(c, s, LOCATE(c, s) + 1)`.

---
[[dbms-154-left-right-substring|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-156-replace|Next →]]

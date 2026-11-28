---
course: DBMS
kind: lesson
module: 11
module_name: "Functions (Math and Conditional)"
order: 150
title: "CONCAT() vs. CONCAT_WS()"
difficulty: Basic
tags: [dbms, dbms-module-11]
status: todo
---
# CONCAT() vs. CONCAT_WS()

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Concept
> `CONCAT(a, b, ...)` glues strings together; `CONCAT_WS(separator, a, b, ...)` ("with separator") puts the separator **between** the values. The key difference is **NULL handling**: `CONCAT` returns NULL if **any** argument is NULL, while `CONCAT_WS` simply **skips** NULL values.

## Key Points

- `CONCAT('Asha', ' ', 'Rao')` = 'Asha Rao'.
- `CONCAT('Asha', NULL)` = **NULL**: one missing piece wipes out the whole result.
- `CONCAT_WS('-', '2024', '01', '15')` = '2024-01-15'.
- `CONCAT_WS(' ', 'Asha', NULL, 'Rao')` = 'Asha Rao': NULLs are skipped, with no doubled separator. Empty strings are **not** skipped.
- If the **separator** itself is NULL, `CONCAT_WS` returns NULL.
- Numbers are converted to strings automatically: `CONCAT('ID-', 42)` = 'ID-42'.
- Standard SQL uses `||` for concatenation; in MySQL `||` means OR unless `PIPES_AS_CONCAT` is enabled.

## Example

```sql
SELECT first_name, middle_name, last_name,
       CONCAT(first_name, ' ', middle_name, ' ', last_name) AS with_concat,
       CONCAT_WS(' ', first_name, middle_name, last_name)   AS with_concat_ws
FROM people;
```

| first_name | middle_name | last_name | with_concat | with_concat_ws |
|---|---|---|---|---|
| Asha | Devi | Rao | Asha Devi Rao | Asha Devi Rao |
| Ravi | NULL | Kumar | NULL | Ravi Kumar |

## Interview Questions

> [!question]- What does CONCAT return if one argument is NULL?
> NULL. Wrap nullable arguments in IFNULL/COALESCE, or use CONCAT_WS, which skips NULLs.

> [!question]- CONCAT vs CONCAT_WS?
> CONCAT joins values directly and returns NULL if any value is NULL. CONCAT_WS inserts a separator between values and skips NULL values (but not empty strings); it returns NULL only if the separator is NULL.

> [!question]- Does `||` concatenate strings in MySQL?
> Not by default: in MySQL `||` is a logical OR. It means concatenation only when the PIPES_AS_CONCAT SQL mode is on; use CONCAT for portable MySQL code.

---
[[dbms-149-string-functions|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-151-lower-upper|Next →]]

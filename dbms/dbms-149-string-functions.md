---
course: DBMS
kind: lesson
module: 11
module_name: "Functions (Math and Conditional)"
order: 149
title: "String Functions"
difficulty: Basic
tags: [dbms, dbms-module-11]
status: todo
---
# String Functions

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Concept
> **String functions** clean, combine, measure, cut and search text inside the database: joining names, normalising case, trimming spaces, extracting a domain from an email, or finding a keyword. In MySQL, positions are **1-based**, and most comparisons follow the column's **collation** (the default `utf8mb4_0900_ai_ci` is case- and accent-insensitive).

## Key Points

- **Combine:** `CONCAT(a, b, ...)`, `CONCAT_WS(sep, a, b, ...)`.
- **Case:** `LOWER(s)` / `UPPER(s)` (aliases `LCASE` / `UCASE`).
- **Clean:** `TRIM`, `LTRIM`, `RTRIM`, `REPLACE(s, from, to)`.
- **Measure:** `LENGTH(s)` counts **bytes**, `CHAR_LENGTH(s)` counts **characters**.
- **Cut:** `LEFT(s, n)`, `RIGHT(s, n)`, `SUBSTRING(s, pos, len)`, `SUBSTRING_INDEX(s, delim, count)`.
- **Search:** `LOCATE(sub, s)` / `INSTR(s, sub)` return a 1-based position (0 if missing); `LIKE` and `REGEXP` match patterns.
- Functions on a column in `WHERE` (e.g. `LOWER(email) = ...`) prevent normal index use.

## Example

```sql
SELECT CONCAT_WS(' ', first_name, last_name)          AS full_name,
       UPPER(LEFT(first_name, 1))                     AS initial,
       SUBSTRING(email, LOCATE('@', email) + 1)       AS domain,
       CHAR_LENGTH(TRIM(first_name))                  AS name_len
FROM users;
```

| full_name | initial | domain | name_len |
|---|---|---|---|
| Asha Rao | A | gmail.com | 4 |
| Ravi Kumar | R | example.org | 4 |

## Interview Questions

> [!question]- Are string positions 0-based or 1-based in SQL?
> 1-based: `SUBSTRING('data', 1, 2)` returns 'da', and LOCATE returns 1 for a match at the first character (0 means not found).

> [!question]- How do you extract the domain from an email address?
> `SUBSTRING(email, LOCATE('@', email) + 1)`, or `SUBSTRING_INDEX(email, '@', -1)` in MySQL.

> [!question]- Why can `WHERE LOWER(email) = 'a@b.com'` be slow?
> Applying a function to the column means a normal index on email can't be used, forcing a scan. With a case-insensitive collation you can compare directly, or create a functional index on `LOWER(email)`.

---
[[dbms-148-query-quality-analysis|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-150-concat-vs-concat-ws|Next →]]

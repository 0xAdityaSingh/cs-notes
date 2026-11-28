---
course: DBMS
kind: lesson
module: 11
module_name: "Functions (Math and Conditional)"
order: 151
title: "LOWER() / UPPER()"
difficulty: Basic
tags: [dbms, dbms-module-11]
status: todo
---
# LOWER() / UPPER()

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Concept
> `LOWER(s)` and `UPPER(s)` convert text to lower or upper case (`LCASE` and `UCASE` are synonyms). They're used to **normalise** data for display and storage. For **comparisons**, MySQL's default collation is already case-insensitive, so `'abc' = 'ABC'` is true without any conversion.

## Key Points

- `UPPER('MySql')` = 'MYSQL'; `LOWER('MySql')` = 'mysql'.
- With a `_ci` collation (default `utf8mb4_0900_ai_ci`), comparisons and `LIKE` ignore case already.
- Case-sensitive comparison: use a `_cs` or `_bin` collation, e.g. `WHERE name COLLATE utf8mb4_bin = 'Asha'`.
- `LOWER(col)` in `WHERE` disables normal index use; MySQL 8 supports a **functional index** on `(LOWER(col))`.
- No effect on **binary** strings (`BINARY`, `VARBINARY`, `BLOB`); convert them to a character set first.
- Normalise once on write (e.g. store emails lowercased) instead of converting on every read.

## Example

```sql
SELECT name,
       UPPER(name)                     AS upper_name,
       LOWER(email)                    AS normalised_email,
       name = 'asha'                   AS ci_match,   -- 1 with a _ci collation
       name COLLATE utf8mb4_bin = 'asha' AS cs_match  -- 0: exact-case comparison
FROM users WHERE id = 1;
```

| name | upper_name | normalised_email | ci_match | cs_match |
|---|---|---|---|---|
| Asha | ASHA | asha@mail.com | 1 | 0 |

## Interview Questions

> [!question]- Is `WHERE name = 'asha'` case-sensitive in MySQL?
> Not with the default case-insensitive (_ci) collation: it matches 'Asha', 'ASHA' and so on. Use a _bin or _cs collation for a case-sensitive comparison.

> [!question]- Why avoid `WHERE LOWER(email) = ?` on a large table?
> Wrapping the column in a function prevents using a regular index on email. Rely on the _ci collation, store normalised values, or add a functional index on LOWER(email).

> [!question]- Do LOWER and UPPER work on binary strings?
> No. Binary strings have no character set, so case conversion doesn't apply; convert with CONVERT(... USING utf8mb4) first.

---
[[dbms-150-concat-vs-concat-ws|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-152-trim-ltrim-rtrim|Next →]]

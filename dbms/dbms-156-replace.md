---
course: DBMS
kind: lesson
module: 11
module_name: "Functions (Math and Conditional)"
order: 156
title: "REPLACE()"
difficulty: Basic
tags: [dbms, dbms-module-11]
status: todo
---
# REPLACE()

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Concept
> `REPLACE(str, from_str, to_str)` returns `str` with **every** occurrence of `from_str` replaced by `to_str`. In MySQL the match is **case-sensitive**, even under a case-insensitive collation. It's used for data cleanup (removing characters, standardising formats), often inside an `UPDATE`.

## Key Points

- `REPLACE('a-b-c', '-', '')` = 'abc': replacing with an empty string deletes characters.
- All occurrences are replaced, not just the first.
- Case-sensitive: `REPLACE('Data DATA data', 'data', 'X')` = 'Data DATA X'.
- Nest calls to replace several things: `REPLACE(REPLACE(phone, '-', ''), ' ', '')`.
- For patterns, MySQL 8 has `REGEXP_REPLACE(str, pattern, replacement)`.
- In `UPDATE ... SET col = REPLACE(col, ...)`, always add a `WHERE col LIKE '%from%'` to touch only rows that change.
- Don't confuse it with `REPLACE INTO`, a different statement (delete + insert on key conflict).

## Example

```sql
SELECT phone,
       REPLACE(REPLACE(REPLACE(phone, '-', ''), ' ', ''), '+91', '') AS digits_only
FROM contacts;

UPDATE products
SET    description = REPLACE(description, 'colour', 'color')
WHERE  description LIKE '%colour%';
```

| phone | digits_only |
|---|---|
| +91 98765-43210 | 9876543210 |
| 98765 43211 | 9876543211 |

## Interview Questions

> [!question]- Does REPLACE replace all occurrences or only the first?
> All occurrences of the search string.

> [!question]- Is REPLACE case-sensitive in MySQL?
> Yes. It matches the search string exactly, regardless of the column's case-insensitive collation. Use REGEXP_REPLACE with a case-insensitive pattern for flexible matching.

> [!question]- What's the difference between the REPLACE() function and REPLACE INTO?
> REPLACE() is a string function that substitutes text in a value. REPLACE INTO is a data-modification statement that inserts a row, first deleting any existing row with the same primary or unique key.

---
[[dbms-155-locate-instr|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-157-pattern-matching-with-like|Next →]]

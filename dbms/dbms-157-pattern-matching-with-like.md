---
course: DBMS
kind: lesson
module: 11
module_name: "Functions (Math and Conditional)"
order: 157
title: "Pattern Matching with LIKE"
difficulty: Basic
tags: [dbms, dbms-module-11]
status: todo
---
# Pattern Matching with LIKE

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Concept
> `LIKE` matches strings against a **pattern** with two wildcards: `%` matches **any sequence** of characters (including none) and `_` matches **exactly one** character. `NOT LIKE` inverts it. Under MySQL's default collation, `LIKE` is **case-insensitive**. For real regular expressions, use `REGEXP` / `RLIKE`.

## Key Points

- `'A%'` starts with A; `'%son'` ends with son; `'%data%'` contains data.
- `'_a%'` has 'a' as the second character; `'____'` is exactly 4 characters.
- Match a literal `%` or `_` by escaping: `LIKE '50!%' ESCAPE '!'` (the default escape character is backslash).
- A **leading** wildcard (`'%abc'`) can't use a B-tree index; a prefix pattern (`'abc%'`) can.
- `NULL LIKE 'x%'` is NULL, so `NOT LIKE` also skips NULL rows; add `OR col IS NULL` if you need them.
- Case-sensitive matching: `col LIKE 'A%' COLLATE utf8mb4_bin`.
- `REGEXP '^[A-C][0-9]{3}$'` handles patterns LIKE can't express.

## Example

```sql
SELECT name, email
FROM users
WHERE name LIKE 'A%'               -- starts with A (or a)
  AND email LIKE '%@gmail.com'     -- ends with @gmail.com
  AND name NOT LIKE '_s%';         -- second letter is not s
```

| name | email |
|---|---|
| Anita | anita@gmail.com |
| arjun | arjun.k@gmail.com |

'Asha' is excluded because its second letter is 's'.

## Interview Questions

> [!question]- What's the difference between % and _ in LIKE?
> % matches any number of characters, including zero; _ matches exactly one character.

> [!question]- How do you search for a literal % sign with LIKE?
> Escape it: `LIKE '%50!%%' ESCAPE '!'` treats `!%` as a literal percent sign (backslash is the default escape character).

> [!question]- Why is `LIKE '%term'` slow on big tables?
> A pattern that starts with a wildcard has no fixed prefix, so a B-tree index can't narrow the search and MySQL scans every row. Prefix patterns like `'term%'` can use the index; full-text indexes help for contains-style searches.

---
[[dbms-156-replace|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-158-exceeding-tweet-length|Next →]]

---
course: DBMS
kind: lesson
module: 11
module_name: "Functions (Math and Conditional)"
order: 153
title: "LENGTH() vs CHAR_LENGTH()"
difficulty: Basic
tags: [dbms, dbms-module-11]
status: todo
---
# LENGTH() vs CHAR_LENGTH()

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Concept
> `LENGTH(s)` returns the size of a string in **bytes**; `CHAR_LENGTH(s)` (alias `CHARACTER_LENGTH`) returns the number of **characters**. For plain ASCII text they're equal, but with multi-byte characters (accents, non-Latin scripts) in `utf8mb4` they differ, and character limits must use `CHAR_LENGTH`.

## Key Points

- `utf8mb4` uses 1 byte for ASCII, 2 bytes for characters like `é`, 3 bytes for most CJK and Indic characters, 4 bytes for supplementary characters.
- `LENGTH('hello')` = 5 and `CHAR_LENGTH('hello')` = 5.
- `LENGTH('héllo')` = 6 but `CHAR_LENGTH('héllo')` = 5.
- `LENGTH('日本')` = 6 but `CHAR_LENGTH('日本')` = 2.
- `OCTET_LENGTH` is a synonym for `LENGTH`. `VARCHAR(n)` limits **characters**, not bytes.
- Use `CHAR_LENGTH` for user-facing limits (tweet length, name length); `LENGTH` for storage and byte limits.
- Trailing spaces count in both: `CHAR_LENGTH('ab  ')` = 4.

## Example

```sql
SELECT word, LENGTH(word) AS bytes, CHAR_LENGTH(word) AS chars
FROM words;
```

| word | bytes | chars |
|---|---|---|
| hello | 5 | 5 |
| héllo | 6 | 5 |
| 日本 | 6 | 2 |

## Interview Questions

> [!question]- LENGTH vs CHAR_LENGTH in MySQL?
> LENGTH returns the number of bytes; CHAR_LENGTH returns the number of characters. They differ for multi-byte characters in encodings like utf8mb4.

> [!question]- Which should you use to enforce a 280-character tweet limit?
> CHAR_LENGTH, because the limit is about characters the user sees, and a multi-byte character must count as one.

> [!question]- What does LENGTH('日本') return in utf8mb4?
> 6, since each of those characters takes 3 bytes. CHAR_LENGTH returns 2.

---
[[dbms-152-trim-ltrim-rtrim|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-154-left-right-substring|Next →]]

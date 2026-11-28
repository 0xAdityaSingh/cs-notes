---
course: DBMS
kind: lesson
module: 11
module_name: "Functions (Math and Conditional)"
order: 152
title: "TRIM() / LTRIM() / RTRIM()"
difficulty: Basic
tags: [dbms, dbms-module-11]
status: todo
---
# TRIM() / LTRIM() / RTRIM()

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Concept
> `TRIM(s)` removes **leading and trailing spaces**; `LTRIM(s)` removes them only from the left and `RTRIM(s)` only from the right. The full `TRIM([BOTH | LEADING | TRAILING] [chars] FROM s)` form removes any **given string** from one or both ends. None of them touch spaces **inside** the text.

## Key Points

- `TRIM('  hi  ')` = 'hi'; `LTRIM('  hi  ')` = 'hi  '; `RTRIM('  hi  ')` = '  hi'.
- `TRIM(BOTH 'x' FROM 'xxabcxx')` = 'abc'.
- `TRIM(LEADING '0' FROM '000123')` = '123'; `TRIM(TRAILING '.' FROM 'end...')` = 'end'.
- The remove-string is matched as a **whole string**, repeatedly: `TRIM(BOTH 'ab' FROM 'ababXab')` = 'X'.
- Plain TRIM only removes **spaces**, not tabs or newlines; strip those with `TRIM(BOTH CHAR(9) FROM s)` or `REPLACE`.
- Inner spaces stay: collapse them with `REGEXP_REPLACE(s, ' +', ' ')` (MySQL 8).

## Example

```sql
SELECT CONCAT('[', raw_name, ']')                  AS raw,
       CONCAT('[', TRIM(raw_name), ']')            AS trimmed,
       CONCAT('[', LTRIM(raw_name), ']')           AS left_trimmed,
       TRIM(LEADING '0' FROM account_no)           AS account
FROM signups;
```

| raw | trimmed | left_trimmed | account |
|---|---|---|---|
| [  Asha ] | [Asha] | [Asha ] | 4521 |
| [Ravi  Kumar ] | [Ravi  Kumar] | [Ravi  Kumar ] | 77 |

The double space inside 'Ravi  Kumar' survives every TRIM.

## Interview Questions

> [!question]- TRIM vs LTRIM vs RTRIM?
> TRIM removes spaces from both ends, LTRIM only from the start, RTRIM only from the end. Spaces in the middle are never removed.

> [!question]- How do you remove leading zeros from '000123'?
> `TRIM(LEADING '0' FROM '000123')`, which returns '123'.

> [!question]- Why might TRIM not clean a value imported from a file?
> TRIM removes only spaces by default; tabs, carriage returns and newlines remain. Remove them explicitly with TRIM(BOTH CHAR(13) FROM ...), REPLACE or REGEXP_REPLACE.

---
[[dbms-151-lower-upper|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-153-length-vs-char-length|Next →]]

---
course: DBMS
kind: lesson
module: 11
module_name: "Functions (Math and Conditional)"
order: 154
title: "LEFT() / RIGHT() / SUBSTRING()"
difficulty: Basic
tags: [dbms, dbms-module-11]
status: todo
---
# LEFT() / RIGHT() / SUBSTRING()

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Concept
> `LEFT(s, n)` returns the first `n` characters, `RIGHT(s, n)` the last `n`, and `SUBSTRING(s, pos, len)` (alias `SUBSTR`, `MID`) returns `len` characters starting at **1-based** position `pos`. A **negative** `pos` counts from the end. `SUBSTRING_INDEX(s, delim, count)` splits on a delimiter.

## Key Points

- `LEFT('database', 4)` = 'data'; `RIGHT('database', 4)` = 'base'.
- `SUBSTRING('database', 5)` = 'base' (to the end); `SUBSTRING('database', 3, 2)` = 'ta'.
- `SUBSTRING('database', -4)` = 'base': negative positions count back from the end.
- `SUBSTRING('database', 0)` returns '' (position 0 doesn't exist in MySQL).
- `SUBSTRING_INDEX('a.b.c', '.', 2)` = 'a.b'; `SUBSTRING_INDEX('a.b.c', '.', -1)` = 'c'.
- If `n` or `len` is larger than the string, you just get the whole remaining string; no error.

## Example

```sql
SELECT email,
       LEFT(email, LOCATE('@', email) - 1)   AS username,
       SUBSTRING_INDEX(email, '@', -1)       AS domain,
       RIGHT(phone, 4)                       AS last4,
       SUBSTRING(order_code, 4, 3)           AS region
FROM customers;
```

| email | username | domain | last4 | region |
|---|---|---|---|---|
| asha@gmail.com | asha | gmail.com | 3210 | DEL |
| ravi.k@corp.in | ravi.k | corp.in | 9988 | MUM |

`order_code` values look like `ORDDEL0042`, so characters 4–6 are the region.

## Interview Questions

> [!question]- What does SUBSTRING('database', -4) return?
> 'base'. A negative start position counts from the end of the string.

> [!question]- How do you get everything after the last '/' in a path?
> `SUBSTRING_INDEX(path, '/', -1)`, which returns the part after the final delimiter.

> [!question]- What does SUBSTRING(s, 0, 3) return in MySQL?
> An empty string: positions start at 1, and position 0 is treated as before the string, so nothing is returned.

---
[[dbms-153-length-vs-char-length|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-155-locate-instr|Next →]]

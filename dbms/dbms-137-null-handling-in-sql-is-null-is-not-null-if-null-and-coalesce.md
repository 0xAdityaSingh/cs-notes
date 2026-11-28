---
course: DBMS
kind: lesson
module: 11
module_name: "Functions (Math and Conditional)"
order: 137
title: "NULL Handling in SQL: IS NULL, IS NOT NULL, IF NULL(), and COALESCE()"
difficulty: Core
tags: [dbms, dbms-module-11]
status: todo
---
# NULL Handling in SQL: IS NULL, IS NOT NULL, IF NULL(), and COALESCE()

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Concept
> **NULL means "unknown" or "missing"**, not zero or empty. Any comparison with NULL (`= NULL`, `<> NULL`, `> NULL`) gives **UNKNOWN**, and `WHERE` keeps only rows where the condition is **TRUE**. So you test for NULL with `IS NULL` / `IS NOT NULL`, and replace it with `IFNULL` or `COALESCE`.

## Key Points

- SQL uses **three-valued logic**: TRUE, FALSE, UNKNOWN. `NULL = NULL` is UNKNOWN, not TRUE.
- `WHERE col = NULL` never matches anything; use `WHERE col IS NULL`.
- MySQL's **null-safe equality** `a <=> b` is TRUE when both are NULL (standard: `IS NOT DISTINCT FROM`).
- `COALESCE(a, b, c)` returns the first non-NULL argument; `IFNULL(a, b)` is the two-argument form.
- Aggregates **ignore NULLs**: `AVG(col)` divides by the non-NULL count; `COUNT(col)` skips NULLs but `COUNT(*)` counts every row.
- **NOT IN trap:** `x NOT IN (1, NULL)` is never TRUE, so a NULL in a subquery result returns no rows. Use `NOT EXISTS` instead.

## Example

```mermaid
flowchart LR
    A["WHERE condition"] --> B{"Result?"}
    B -->|TRUE| K["Row kept"]
    B -->|FALSE| X["Row dropped"]
    B -->|"UNKNOWN (NULL involved)"| X
```

```sql
SELECT name, phone,
       phone IS NULL               AS missing,
       IFNULL(phone, 'not given')  AS phone_display,
       COALESCE(phone, email, 'no contact') AS best_contact
FROM customers;
```

| name | phone | missing | phone_display | best_contact |
|---|---|---|---|---|
| Asha | 98765 | 0 | 98765 | 98765 |
| Ravi | NULL | 1 | not given | ravi@mail.com |
| Mina | NULL | 1 | not given | no contact |

## Interview Questions

> [!question]- Why does `WHERE phone = NULL` return no rows?
> Comparing anything with NULL yields UNKNOWN, not TRUE, and WHERE only keeps TRUE rows. Use `WHERE phone IS NULL`.

> [!question]- COUNT(*) vs COUNT(column)?
> COUNT(*) counts all rows. COUNT(column) counts only rows where that column is not NULL.

> [!question]- Why can NOT IN with a subquery return no rows at all?
> If the subquery returns a NULL, `x NOT IN (..., NULL)` evaluates to UNKNOWN for every x, so nothing passes the filter. NOT EXISTS, or filtering NULLs out of the subquery, avoids this.

---
[[dbms-136-greatest-least-and-if-null|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-138-call-count-between-pairs|Next →]]

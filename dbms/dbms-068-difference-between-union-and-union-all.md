---
course: DBMS
kind: lesson
module: 8
module_name: "Set Operations"
order: 68
title: "Difference Between UNION and UNION ALL"
difficulty: Core
tags: [dbms, dbms-module-8]
status: todo
---
# Difference Between UNION and UNION ALL

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 8: Set Operations</span>

> [!abstract] Concept
> `UNION` and `UNION ALL` both stack query results. The only difference is that **`UNION` removes duplicate rows** and **`UNION ALL` keeps them**. That one difference affects correctness (counts and sums) and performance.

## Key Points

- `UNION` = `UNION ALL` + `DISTINCT` on the combined result.
- `UNION ALL` is faster: no sort/hash for de-duplication.
- `UNION` can silently **change totals**: two genuine sales of `('pen', 10)` collapse into one.
- Default to `UNION ALL`; use `UNION` only when you really want distinct rows.
- Both need matching column count and compatible types; both take column names from the first query.

## Example

`customers_2023`

| name |
|---|
| Asha |
| Ravi |
| Meera |

`customers_2024`

| name |
|---|
| Ravi |
| John |
| Meera |

| | `UNION` | `UNION ALL` |
|---|---|---|
| Duplicates | Removed | Kept |
| Rows here | 4 | 6 |
| Extra work | Sort / hash to de-duplicate | None |
| Speed | Slower | Faster |
| Safe for SUM / COUNT afterwards | No (can drop real rows) | Yes |

## Interview Questions

> [!question]- What is the difference between UNION and UNION ALL?
> UNION removes duplicate rows from the combined result; UNION ALL keeps all rows. UNION ALL is faster because it doesn't de-duplicate.

> [!question]- Give an example where UNION gives a wrong answer.
> Summing sales from two tables where the same (product, qty) row legitimately appears twice: UNION keeps one copy, so the total comes out too low.

> [!question]- Is `SELECT ... UNION SELECT ...` the same as `SELECT DISTINCT * FROM (... UNION ALL ...)`?
> Yes, they return the same rows; UNION is effectively UNION ALL followed by DISTINCT.

---
[[dbms-067-union-all|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-069-intersection|Next →]]

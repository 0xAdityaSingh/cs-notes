---
course: DBMS
kind: lesson
module: 8
module_name: "Set Operations"
order: 66
title: "UNION"
difficulty: Basic
tags: [dbms, dbms-module-8]
status: todo
---
# UNION

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 8: Set Operations</span>

> [!abstract] Concept
> `UNION` stacks the rows of two queries and **removes duplicate rows** from the combined result, like a mathematical set union. Because it must find duplicates, the database sorts or hashes the whole result, so it's slower than `UNION ALL`.

## Key Points

- Duplicates are judged on the **entire row** (all selected columns), not one column.
- Duplicates are removed **within** each query too, not just across them.
- Two `NULL`s are treated as equal for duplicate removal.
- Use it when the same row could legitimately come from both sources and you want it once.
- Add a literal column (e.g. `'archive' AS source`) when you need to know where each row came from; note that this can make otherwise-equal rows distinct.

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

```sql
SELECT name FROM customers_2023
UNION
SELECT name FROM customers_2024
ORDER BY name;
```

| name |
|---|
| Asha |
| John |
| Meera |
| Ravi |

Ravi and Meera appear in both tables but only once in the result: 4 rows instead of 6.

## Interview Questions

> [!question]- Does UNION compare one column or the whole row for duplicates?
> The whole row: two rows are duplicates only if every selected column is equal (NULLs count as equal).

> [!question]- Why is UNION slower than UNION ALL?
> It has to de-duplicate the combined result, which needs a sort or hash over all rows. UNION ALL just appends rows.

> [!question]- You UNION a list with itself. What do you get?
> The distinct rows of that list: UNION removes duplicates within each input as well as across them.

---
[[dbms-065-merging-query-results|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-067-union-all|Next →]]

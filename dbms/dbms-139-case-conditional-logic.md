---
course: DBMS
kind: lesson
module: 11
module_name: "Functions (Math and Conditional)"
order: 139
title: "Case Conditional Logic"
difficulty: Core
tags: [dbms, dbms-module-11]
status: todo
---
# Case Conditional Logic

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Concept
> `CASE` is SQL's **if / else-if / else**. It's an **expression**: it evaluates conditions in order and returns the value of the **first** branch that matches, so it can go anywhere a value can: `SELECT`, `WHERE`, `ORDER BY`, `GROUP BY`, `UPDATE ... SET`. MySQL also has the shorter `IF(cond, a, b)` function for a single condition.

## Key Points

- Two forms: **simple** `CASE col WHEN v1 THEN ... END` and **searched** `CASE WHEN cond THEN ... END`.
- Branches are checked **top to bottom**; the first TRUE one wins, the rest are skipped.
- No branch matches and no `ELSE` → the result is **NULL**.
- All branches should return **compatible types**.
- `IF(cond, a, b)` (MySQL) is a shortcut for a two-way CASE; CASE is standard and portable.
- Typical uses: labelling and bucketing, conditional aggregation (pivots), custom sort orders, conditional updates.

## Example

```mermaid
flowchart TD
    S["CASE"] --> W1{"WHEN marks >= 90"}
    W1 -->|true| A["'A'"]
    W1 -->|false| W2{"WHEN marks >= 75"}
    W2 -->|true| B["'B'"]
    W2 -->|false| E["ELSE 'C'"]
```

```sql
SELECT name, marks,
       CASE WHEN marks >= 90 THEN 'A'
            WHEN marks >= 75 THEN 'B'
            ELSE 'C' END              AS grade,
       IF(marks >= 40, 'pass', 'fail') AS result
FROM students;
```

| name | marks | grade | result |
|---|---|---|---|
| Asha | 93 | A | pass |
| Ravi | 78 | B | pass |
| Mina | 35 | C | fail |

## Interview Questions

> [!question]- What does CASE return when no WHEN matches and there's no ELSE?
> NULL.

> [!question]- CASE vs IF() in MySQL?
> IF(cond, a, b) handles one condition and is MySQL-specific. CASE handles many branches and is standard SQL, so it works in every database.

> [!question]- Why does the order of WHEN branches matter?
> CASE returns the first branch whose condition is TRUE. If `marks >= 75` came before `marks >= 90`, a 93 would be graded 'B'.

---
[[dbms-138-call-count-between-pairs|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-140-case-basics|Next →]]

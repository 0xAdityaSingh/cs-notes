---
course: DBMS
kind: lesson
module: 14
module_name: "Window Functions"
order: 181
title: "Value Window Functions"
difficulty: Core
tags: [dbms, dbms-module-14]
status: todo
---
# Value Window Functions

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 14: Window Functions</span>

> [!abstract] Concept
> **Value functions** return a value from a specific position in the frame: `FIRST_VALUE(x)`, `LAST_VALUE(x)` and `NTH_VALUE(x, n)`. They're useful for "compare with the best / first / latest in the group". The big pitfall: they respect the **frame**, and the default frame ends at the **current row**.

## Key Points

- `FIRST_VALUE(x)`: x from the first row of the frame.
- `LAST_VALUE(x)`: x from the last row of the frame, which by default is the current row (or its last peer), not the partition's last row.
- Fix: `ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING`, or use `FIRST_VALUE` with the reverse order.
- `NTH_VALUE(x, n)`: x from the n-th row of the frame; NULL until the frame has n rows.
- Use a named window to avoid repeating long frame clauses.

## Example

```sql
SELECT name, dept, salary,
       FIRST_VALUE(name) OVER (PARTITION BY dept ORDER BY salary DESC, name) AS top_earner,
       LAST_VALUE(name)  OVER (PARTITION BY dept ORDER BY salary DESC, name) AS last_default,
       LAST_VALUE(name)  OVER (PARTITION BY dept ORDER BY salary DESC, name
                               ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS lowest_earner,
       NTH_VALUE(name, 2) OVER (PARTITION BY dept ORDER BY salary DESC, name) AS second
FROM emp
ORDER BY dept, salary DESC, name
```

| name | dept | salary | top_earner | last_default | lowest_earner | second |
|---|---|---|---|---|---|---|
| Asha | Eng | 120 | Asha | Asha | Dev | NULL |
| Ben | Eng | 100 | Asha | Ben | Dev | Ben |
| Cara | Eng | 100 | Asha | Cara | Dev | Ben |
| Dev | Eng | 90 | Asha | Dev | Dev | Ben |
| Esha | Sales | 80 | Esha | Esha | Gita | NULL |
| Farid | Sales | 80 | Esha | Farid | Gita | Farid |
| Gita | Sales | 70 | Esha | Gita | Gita | Farid |

`last_default` just repeats the current row's name: the default frame stops at the current row. Widening the frame gives the real lowest earner.

## Interview Questions

> [!question]- Why does LAST_VALUE often return the current row's value?
> With ORDER BY, the default frame is RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW, so the last row of the frame is the current row (or its last peer). Specify ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING.

> [!question]- How else can you get the last value in a partition?
> FIRST_VALUE with the ORDER BY reversed, e.g. FIRST_VALUE(x) OVER (PARTITION BY g ORDER BY d DESC).

> [!question]- What does NTH_VALUE return for the first row?
> NULL, if the frame doesn't yet contain n rows (with the default frame, the first row only sees itself).

---
[[dbms-180-window-frames|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-182-distribution-helpers|Next →]]

---
course: DBMS
kind: lesson
module: 14
module_name: "Window Functions"
order: 177
title: "Core Mental Model (OVER, PARTITION BY, ORDER BY)"
difficulty: Core
tags: [dbms, dbms-module-14]
status: todo
---
# Core Mental Model (OVER, PARTITION BY, ORDER BY)

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 14: Window Functions</span>

> [!abstract] Concept
> Everything inside `OVER (...)` answers three questions: **which rows belong together** (`PARTITION BY`), **in what order** (`ORDER BY`), and **which subset of the partition is visible from the current row** (the frame). The function is then evaluated once per row against that window.

## Key Points

- `PARTITION BY a` restarts the computation for each distinct value of `a`, like a GROUP BY that doesn't collapse.
- `ORDER BY` inside `OVER` is required for ranking and offset functions, and it changes aggregates into **running** aggregates.
- With `ORDER BY` and no explicit frame, the default frame is `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`: rows with equal sort keys (peers) are included together.
- Without `ORDER BY`, the frame is the whole partition.
- The `ORDER BY` inside `OVER` does **not** sort the final output; add an outer `ORDER BY` for that.
- You can partition and order by expressions, not just columns.

## Example

Same `SUM(salary)` with three different windows:

```sql
SELECT name, dept, salary,
       SUM(salary) OVER ()                                  AS total_all,
       SUM(salary) OVER (PARTITION BY dept)                 AS total_dept,
       SUM(salary) OVER (PARTITION BY dept ORDER BY salary DESC) AS running_dept
FROM emp
ORDER BY dept, salary DESC
```

| name | dept | salary | total_all | total_dept | running_dept |
|---|---|---|---|---|---|
| Asha | Eng | 120 | 640 | 410 | 120 |
| Ben | Eng | 100 | 640 | 410 | 320 |
| Cara | Eng | 100 | 640 | 410 | 320 |
| Dev | Eng | 90 | 640 | 410 | 410 |
| Esha | Sales | 80 | 640 | 230 | 160 |
| Farid | Sales | 80 | 640 | 230 | 160 |
| Gita | Sales | 70 | 640 | 230 | 230 |

Ben and Cara tie on 100, so they are **peers**: the default `RANGE` frame includes both, and both show the running total 320.

```mermaid
flowchart TD
    R[All rows] -->|PARTITION BY dept| P1[Eng partition]
    R -->|PARTITION BY dept| P2[Sales partition]
    P1 -->|ORDER BY salary DESC| O1[Ordered Eng rows]
    O1 -->|frame| F1["Rows visible from the current row"]
    F1 --> V[Function value for the current row]
```

## Interview Questions

> [!question]- What does PARTITION BY do?
> It divides the rows into groups; the window function is computed independently within each group, and every row keeps its identity.

> [!question]- What is the default frame when ORDER BY is present?
> RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW, so all peers (rows with the same ORDER BY value) are included. That's why tied rows get the same running total.

> [!question]- Does ORDER BY inside OVER sort the query output?
> No. It only orders rows for the window computation; the final order needs an outer ORDER BY.

---
[[dbms-176-everything-about-window-functions|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-178-ranking-functions|Next →]]

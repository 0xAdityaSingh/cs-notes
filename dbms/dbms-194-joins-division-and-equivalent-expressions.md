---
course: DBMS
kind: lesson
module: 15
module_name: "Relational Algebra"
order: 194
title: "Joins, division and equivalent expressions"
difficulty: 
tags: [dbms, dbms-module-15]
status: todo
---
# Joins, division and equivalent expressions

<span class="badge topic">DBMS</span> <span class="badge topic">Module 15: Relational Algebra</span>

> [!abstract] Concept
> **Joins** in relational algebra are shorthand for a product followed by a selection: `R ⋈θ S = σθ (R × S)`. **Division** `R ÷ S` answers "for all" questions: which values in R are paired with **every** tuple in S. Because the same answer can be written many ways, the optimizer uses **equivalence rules** to pick the cheapest form.
>
> Running example (results below were checked by running the equivalent SQL):
>
> | Student | | |
> |---|---|---|
> | **sid** | **name** | **dept** |
> | 1 | Asha | CS |
> | 2 | Ravi | EE |
> | 3 | Meera | CS |
> | 4 | John | ME |
>
> | Enrolled | |
> |---|---|
> | **sid** | **cid** |
> | 1 | C1 |
> | 1 | C2 |
> | 2 | C1 |
> | 3 | C1 |
> | 3 | C2 |
> | 4 | C3 |
>
> `Course(cid, title)` = (C1, Databases), (C2, Operating Systems), (C3, Networks).
>
> `Required(cid)` = C1, C2.

## Key Points

- **Theta join** `R ⋈θ S = σθ (R × S)`; **equijoin** uses only `=`.
- **Natural join** `R ⋈ S`: equijoin on all common attribute names, keeping one copy of each.
- **Outer joins** (⟕ ⟖ ⟗) keep unmatched tuples padded with NULLs.
- **Division** `R(a, b) ÷ S(b)` = values of `a` paired with every `b` in S: `π a(R) − π a((π a(R) × S) − R)`.
- SQL has no `DIVIDE`: use double `NOT EXISTS` or `GROUP BY ... HAVING COUNT(DISTINCT) = (SELECT COUNT(*) ...)`.
- **Equivalences** the optimizer uses: push σ below joins, cascade σ and π, joins are commutative and associative.
- **Semi-join** ⋉ keeps R tuples that have a match in S (SQL `EXISTS` / `IN`); **anti-join** keeps those without (`NOT EXISTS`).

## Example

**Join:** CS students and their course titles.
`π name, title (σ dept='CS' (Student) ⋈ Enrolled ⋈ Course)`
→ (Asha, Databases), (Asha, Operating Systems), (Meera, Databases), (Meera, Operating Systems)

**Division:** students enrolled in **all** required courses.
`Enrolled ÷ Required` → sid **1, 3** (Asha and Meera).

```sql
-- double NOT EXISTS: "no required course the student is missing"
SELECT s.name
FROM Student s
WHERE NOT EXISTS (
    SELECT 1 FROM Required r
    WHERE NOT EXISTS (
        SELECT 1 FROM Enrolled e WHERE e.sid = s.sid AND e.cid = r.cid));

-- counting version
SELECT e.sid
FROM Enrolled e JOIN Required r ON e.cid = r.cid
GROUP BY e.sid
HAVING COUNT(DISTINCT e.cid) = (SELECT COUNT(*) FROM Required);
```

**Equivalence (selection pushdown):** these return the same rows, but the second filters before joining:
```mermaid
flowchart BT
    subgraph Before[Before]
        S1[(Student)] --> J1["⋈ sid"]
        E1[(Enrolled)] --> J1
        J1 --> F1["σ dept = 'CS' AND cid = 'C1'"]
    end
    subgraph After[After pushdown]
        S2[(Student)] --> F2["σ dept = 'CS'"]
        E2[(Enrolled)] --> F3["σ cid = 'C1'"]
        F2 --> J2["⋈ sid"]
        F3 --> J2
    end
```
Both give Asha and Meera.

## Interview Questions

> [!question]- Express a theta join using basic operators.
> R ⋈θ S = σθ(R × S): take the Cartesian product, then keep the pairs that satisfy θ.

> [!question]- What query does division answer, and how do you write it in SQL?
> "Find X related to all Y", e.g. students who took every required course. In SQL use double NOT EXISTS (there is no required course the student lacks) or GROUP BY with HAVING COUNT(DISTINCT course) = total required.

> [!question]- Why does the optimizer push selections down?
> Filtering early shrinks the inputs to joins, which are the expensive operators. σ commutes with ⋈ when the predicate only uses one side's attributes, so the result is unchanged but far fewer tuples are joined.

---
[[dbms-193-core-relational-operations|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-195-editing-data-and-tables|Next →]]

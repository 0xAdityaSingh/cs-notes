---
course: DBMS
kind: lesson
module: 15
module_name: "Relational Algebra"
order: 193
title: "Core relational operations"
difficulty: 
tags: [dbms, dbms-module-15]
status: todo
---
# Core relational operations

<span class="badge topic">DBMS</span> <span class="badge topic">Module 15: Relational Algebra</span>

> [!abstract] Concept
> **Relational algebra** is the formal query language behind SQL. Each operator takes one or two **relations** (sets of tuples) and returns a new relation, so operators can be **composed** into expressions. The optimizer rewrites your SQL into an algebra tree and transforms it into a cheaper equivalent before running it.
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

## Key Points

- **Selection σ** (filter rows): `σ dept='CS' (Student)` ↔ `WHERE`.
- **Projection π** (keep columns, removes duplicates in pure algebra): `π dept (Student)` ↔ `SELECT DISTINCT`.
- **Union ∪, Difference −, Intersection ∩**: need **union-compatible** relations (same arity, compatible domains) ↔ `UNION`, `EXCEPT`, `INTERSECT`.
- **Cartesian product ×**: every pairing of tuples, |R| × |S| rows ↔ `CROSS JOIN`.
- **Rename ρ**: rename a relation or attributes, needed for self-joins.
- Algebra works on **sets**; SQL works on **bags** (duplicates kept unless `DISTINCT`).
- σ, π, ∪, −, × and ρ are the **fundamental** operators; join, intersection and division can be derived from them.

## Example

| Expression | SQL | Result |
|---|---|---|
| `σ dept='CS' (Student)` | `SELECT * FROM Student WHERE dept = 'CS'` | (1, Asha, CS), (3, Meera, CS) |
| `π dept (Student)` | `SELECT DISTINCT dept FROM Student` | CS, EE, ME |
| `π sid (σ dept='CS' (Student)) ∪ π sid (σ cid='C3' (Enrolled))` | `... UNION ...` | 1, 3, 4 |
| `π sid (Student) − π sid (σ cid='C1' (Enrolled))` | `... EXCEPT ...` | 4 |
| `π sid (σ cid='C1' (Enrolled)) ∩ π sid (σ cid='C2' (Enrolled))` | `... INTERSECT ...` | 1, 3 |
| `Student × Course` | `SELECT * FROM Student CROSS JOIN Course` | 4 × 3 = **12** rows |

```mermaid
flowchart BT
    S[(Student)] --> SEL["σ dept = 'CS'"]
    SEL --> PRJ["π sid"]
    E[(Enrolled)] --> SEL2["σ cid = 'C3'"]
    SEL2 --> PRJ2["π sid"]
    PRJ --> U["∪"]
    PRJ2 --> U
```
An expression is a tree: leaves are tables, inner nodes are operators, and the root is the answer.

## Interview Questions

> [!question]- Which relational algebra operators are fundamental?
> Selection (σ), projection (π), union (∪), set difference (−), Cartesian product (×) and rename (ρ). Join, intersection and division can all be expressed with these.

> [!question]- What does union-compatible mean?
> Two relations have the same number of attributes, and corresponding attributes have compatible domains. Union, intersection and difference are only defined between union-compatible relations.

> [!question]- How does SQL differ from relational algebra on duplicates?
> Relational algebra is set-based, so projection removes duplicates. SQL uses bag semantics: SELECT keeps duplicates unless you write DISTINCT, and UNION ALL keeps them while UNION removes them.

---
[[dbms-192-most-recent-three-orders-for-each-customer|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-194-joins-division-and-equivalent-expressions|Next →]]

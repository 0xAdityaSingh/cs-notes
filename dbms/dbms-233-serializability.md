---
course: DBMS
kind: lesson
module: 22
module_name: "Transaction Correctness and Concurrency"
order: 233
title: "Serializability"
difficulty: 
tags: [dbms, dbms-module-22]
status: todo
---
# Serializability

<span class="badge topic">DBMS</span> <span class="badge topic">Module 22: Transaction Correctness and Concurrency</span>

> [!abstract] Concept
> A schedule is **serializable** if its result equals that of **some serial schedule** of the same transactions. The practical test is **conflict serializability**: build a **precedence graph** with an edge Ti → Tj for every pair of **conflicting operations** where Ti's comes first. The schedule is conflict serializable **iff the graph has no cycle**, and a topological order gives an equivalent serial order.

## Key Points

- Two operations **conflict** if they belong to different transactions, access the **same item**, and at least one is a **write** (R-W, W-R, W-W).
- Swapping adjacent non-conflicting operations doesn't change the result; conflict-equivalent schedules are related by such swaps.
- **Precedence graph:** nodes = transactions, edge Ti → Tj if an operation of Ti conflicts with and precedes an operation of Tj.
- **Acyclic** → conflict serializable; equivalent serial order = topological sort.
- **View serializability** is broader (allows blind writes) but testing it is NP-complete, so systems use conflict serializability.
- Databases don't check graphs at runtime; they enforce serializability with **2PL**, **SSI** or similar protocols.

## Example

**Schedule S1:** `R2(A) R1(B) W2(A) R3(A) W1(B) W3(A) R2(B) W2(B)`

Conflicts: W1(B) before R2(B)/W2(B) → **T1 → T2**; W2(A) before R3(A)/W3(A) → **T2 → T3**.

```mermaid
flowchart LR
    T1 --> T2 --> T3
```
No cycle → **conflict serializable**, equivalent to the serial order **T1, T2, T3**.

**Schedule S2:** `R1(X) R2(Y) W3(X) R2(X) W1(Y) R3(Y)`

Conflicts: R1(X)→W3(X) gives **T1 → T3**; W3(X)→R2(X) gives **T3 → T2**; R2(Y)→W1(Y) gives **T2 → T1**.

```mermaid
flowchart LR
    T1 --> T3 --> T2 --> T1
```
Cycle T1 → T3 → T2 → T1 → **not conflict serializable**.

(Both graphs were derived and checked for cycles with a script.)

## Interview Questions

> [!question]- When do two operations conflict?
> When they're from different transactions, access the same data item, and at least one of them is a write.

> [!question]- How do you test whether a schedule is conflict serializable?
> Draw the precedence graph: an edge Ti → Tj for each conflicting pair where Ti's operation comes first. The schedule is conflict serializable if and only if the graph is acyclic; a topological order gives the equivalent serial schedule.

> [!question]- Is every view-serializable schedule conflict serializable?
> No. Conflict serializability implies view serializability, but some view-serializable schedules (involving blind writes) aren't conflict serializable.

---
[[dbms-232-transaction-states-boundaries-schedules-and-anomalies|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-234-recoverable-cascadeless-and-strict-schedules|Next →]]

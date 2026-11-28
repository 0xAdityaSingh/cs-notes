---
course: DBMS
kind: lesson
module: 23
module_name: "Crash Recovery and Durability"
order: 239
title: "Checkpoints and recovery boundaries"
difficulty: 
tags: [dbms, dbms-module-23]
status: todo
---
# Checkpoints and recovery boundaries

<span class="badge topic">DBMS</span> <span class="badge topic">Module 23: Crash Recovery and Durability</span>

> [!abstract] Concept
> Without help, recovery would have to scan the **entire log** from the beginning. A **checkpoint** records a point where enough state is on disk that recovery can **start near it**. The checkpoint record lists the transactions **active** at that moment. Recovery then redoes from the checkpoint and undoes any transaction that never committed, including those that started before the checkpoint.

## Key Points

- Simple checkpoint: stop new updates, flush the log and all dirty pages, write `<checkpoint L>` with the active transaction list L.
- **Fuzzy checkpoints** (ARIES, InnoDB) don't stop the system: they record the dirty page table and active transactions while work continues.
- Recovery boundary: redo starts at the checkpoint (ARIES: at the oldest recLSN in the dirty page table).
- **Winners** = committed after the checkpoint → redo. **Losers** = in L or started later, with no commit → undo.
- Undo of a loser may need log records from **before** the checkpoint (it was already active).
- ARIES phases: **Analysis** → **Redo** (repeat history) → **Undo** (losers, writing compensation log records).
- InnoDB writes fuzzy checkpoints continuously; the checkpoint age limits how much redo log recovery must replay.

## Example

| LSN | Record |
|---|---|
| 1 | `<T1 start>` |
| 2 | `<T1, A, 100 → 50>` |
| 3 | `<T2 start>` |
| 4 | `<T2, B, 200 → 250>` |
| 5 | `<T1 commit>` |
| 6 | `<checkpoint {T2}>` |
| 7 | `<T3 start>` |
| 8 | `<T3, C, 300 → 350>` |
| 9 | `<T2, D, 400 → 450>` |
| 10 | `<T3 commit>` |
| 11 | `<T4 start>` |
| 12 | `<T4, E, 500 → 550>` |
| | **crash** |

- **T1** committed before the checkpoint → nothing to do.
- **Winner:** T3 (committed after the checkpoint). **Losers:** T2 (in the checkpoint list, never committed) and T4.
- **Redo** from the checkpoint (repeat history): C = 350, D = 450, E = 550.
- **Undo** losers in reverse log order: E → 500, D → 400, and B → 200 (LSN 4, before the checkpoint).
- Final state: **A = 50, B = 200, C = 350, D = 400, E = 500**. (Computed with a script that replays this log.)

```mermaid
flowchart LR
    A[Crash] --> B["Analysis: from checkpoint, find winners and losers"]
    B --> C["Redo: replay updates from checkpoint"]
    C --> D["Undo: roll back losers, even before the checkpoint"]
    D --> E[Database consistent]
```

## Interview Questions

> [!question]- Why are checkpoints needed?
> They bound recovery time: recovery starts from the last checkpoint instead of scanning and replaying the whole log from the beginning.

> [!question]- In checkpoint-based recovery, which transactions are redone and which undone?
> Transactions that committed after the checkpoint are redone (winners). Transactions active at the checkpoint or started after it that never committed are undone (losers); undo may go back before the checkpoint for losers that were already active.

> [!question]- What are the three phases of ARIES recovery?
> Analysis (scan from the checkpoint to find active transactions and dirty pages), Redo (repeat history from the oldest needed LSN, including losers' updates), and Undo (roll back losers in reverse order, writing compensation log records).

---
[[dbms-238-wal-undo-and-redo-through-a-crash|← Prev]] · [[00-dbms-index|DBMS]]

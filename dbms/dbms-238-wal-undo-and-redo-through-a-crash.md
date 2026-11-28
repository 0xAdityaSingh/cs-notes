---
course: DBMS
kind: lesson
module: 23
module_name: "Crash Recovery and Durability"
order: 238
title: "WAL, undo and redo through a crash"
difficulty: 
tags: [dbms, dbms-module-23]
status: todo
---
# WAL, undo and redo through a crash

<span class="badge topic">DBMS</span> <span class="badge topic">Module 23: Crash Recovery and Durability</span>

> [!abstract] Concept
> **Write-Ahead Logging (WAL)** is the rule that makes crash recovery possible: **a change must be written to the log on stable storage before the changed data page is written**, and a transaction is committed once its **commit log record** is durable. After a crash, the log is used to **redo** changes of committed transactions that hadn't reached the data files, and **undo** changes of uncommitted transactions that had.

## Key Points

- Log records: `<T start>`, `<T, item, old value, new value>`, `<T commit>`, `<T abort>`.
- **WAL rule 1:** log record for an update is flushed **before** the data page (enables undo).
- **WAL rule 2:** all log records of T, including commit, are flushed **before** COMMIT returns (enables redo).
- **Steal** (dirty pages of uncommitted txns may be written) → needs **undo**. **No-force** (pages needn't be written at commit) → needs **redo**. Real systems use steal/no-force.
- Recovery: **redo** committed transactions, **undo** transactions with no commit/abort record.
- InnoDB: **redo log** (`ib_logfile*` / `#innodb_redo`) for redo, **undo tablespaces** for undo; `innodb_flush_log_at_trx_commit = 1` flushes the redo log at every commit.

## Example

Log at crash time (values are before → after):

| LSN | Record |
|---|---|
| 1 | `<T1 start>` |
| 2 | `<T1, A, 100 → 50>` |
| 3 | `<T2 start>` |
| 4 | `<T2, B, 200 → 250>` |
| 5 | `<T1 commit>` |
| 6 | `<T2, C, 300 → 350>` |
| | **crash** |

- **T1** has a commit record → **redo**: A = 50.
- **T2** has no commit → **undo** in reverse order: C = 300, B = 200.

```mermaid
sequenceDiagram
    participant App
    participant Log as Redo log (disk)
    participant Pool as Buffer pool
    participant Data as Data files
    App->>Pool: UPDATE A (page changed in memory)
    Pool->>Log: write log record first (WAL)
    App->>Log: COMMIT → flush log, then return OK
    Pool-->>Data: page written later (no-force)
```

## Interview Questions

> [!question]- What is write-ahead logging?
> A rule that log records describing a change are written to stable storage before the modified data page is, and a transaction's commit record is durable before the commit is acknowledged. This makes both undo and redo possible after a crash.

> [!question]- Why does a database need both undo and redo?
> With steal, uncommitted changes may reach disk, so they must be undone. With no-force, committed changes may not yet be on disk, so they must be redone. Steal/no-force gives the best performance, so both are needed.

> [!question]- Why is writing the log at commit cheaper than writing the data pages?
> The log is appended sequentially, which is fast. The data pages touched by a transaction are scattered across the disk and would require many random writes.

---
[[dbms-237-optimistic-versus-pessimistic-concurrency|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-239-checkpoints-and-recovery-boundaries|Next →]]

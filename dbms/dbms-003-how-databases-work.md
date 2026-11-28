---
course: DBMS
kind: lesson
module: 1
module_name: "Getting Started"
order: 3
title: "How Databases Work"
difficulty: Basic
tags: [dbms, dbms-module-1]
status: todo
---
# How Databases Work

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 1: Getting Started</span>

> [!abstract] Concept
> A database server is a long-running program. Clients connect to it, send SQL, and get results back. Inside, the server **parses** the SQL, **optimizes** it into a plan, **executes** the plan by reading pages from disk into a **buffer pool** in memory, and uses a **log** so committed changes survive crashes.

## Key Points

- Client–server: apps connect over TCP (MySQL default port **3306**) using a driver.
- Data lives in **pages** (InnoDB: 16 KB) on disk, cached in RAM in the **buffer pool**.
- **Indexes** (B+ trees) let the engine find rows without scanning the whole table.
- Changes are written to a **redo log** (write-ahead) before data pages, so commits survive crashes.
- A **lock manager / MVCC** keeps concurrent transactions from corrupting each other.
- MySQL separates the **SQL layer** (parser, optimizer) from **storage engines** (InnoDB is the default).

## Example

```mermaid
sequenceDiagram
    participant App as Application
    participant SQL as MySQL SQL layer
    participant IDB as InnoDB engine
    participant Disk
    App->>SQL: SELECT * FROM orders WHERE id = 42
    SQL->>SQL: parse, check privileges, optimize
    SQL->>IDB: read row via primary key index
    IDB->>IDB: page in buffer pool?
    IDB->>Disk: if not, read 16 KB page
    Disk-->>IDB: page
    IDB-->>SQL: row
    SQL-->>App: result set
```

## Interview Questions

> [!question]- What is the buffer pool?
> An in-memory cache of data and index pages. Reads and writes go through it, so frequently used pages avoid disk I/O.

> [!question]- How does a database survive a crash after COMMIT?
> It writes the change to a write-ahead (redo) log and flushes the log at commit. After a crash, recovery replays the log to restore committed changes.

> [!question]- What is a storage engine in MySQL?
> The component that stores and retrieves data. MySQL's SQL layer is pluggable over engines such as InnoDB (default, transactional) and MyISAM (older, non-transactional).

---
[[dbms-002-why-sql-exists|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-004-database-systems|Next →]]

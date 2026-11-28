---
course: DBMS
kind: lesson
module: 21
module_name: "Transactions and Access Control"
order: 228
title: "Connection, Connection Pool and Commit"
difficulty: Core
tags: [dbms, dbms-module-21]
status: todo
---
# Connection, Connection Pool and Commit

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 21: Transactions and Access Control</span>

> [!abstract] Concept
> A **connection** is a client's session with the database server, with its own state (current database, variables, open transaction). Opening one is **expensive** (TCP + TLS + authentication), so applications use a **connection pool**: a set of open connections reused across requests. **Commit** behaviour is per connection, which is why pooled connections must never be returned with an open transaction.

## Key Points

- Each MySQL connection is served by a server thread and uses memory; `max_connections` caps them (default 151).
- Pools (HikariCP, SQLAlchemy pool, ProxySQL) keep N connections open and lend them out per request.
- Pool size is usually small: roughly `cores × 2` to a few dozen; more connections than the DB can run in parallel just adds contention.
- A transaction belongs to **one connection**: all its statements must run on the same connection.
- Return connections clean: commit or roll back, reset session variables (pools often do this automatically).
- `autocommit` is a session setting; `SET autocommit = 0` means every statement implicitly opens a transaction that stays open until COMMIT.

## Example

```mermaid
sequenceDiagram
    participant R1 as Request 1
    participant P as Connection pool
    participant DB as MySQL
    R1->>P: borrow connection
    P-->>R1: conn #3 (already open)
    R1->>DB: START TRANSACTION, UPDATE ..., COMMIT
    R1->>P: return conn #3 (no open transaction)
    Note over P,DB: conn #3 stays open, reused by the next request
```

```python
# Every statement in one transaction must use the same connection
with pool.connect() as conn:          # borrow
    with conn.begin():                # START TRANSACTION ... COMMIT / ROLLBACK
        conn.execute(debit)
        conn.execute(credit)
# connection returned to the pool here
```

## Interview Questions

> [!question]- Why use a connection pool?
> Creating a database connection involves network round trips, TLS and authentication. A pool reuses already-open connections, cutting latency and capping the number of server connections.

> [!question]- Why shouldn't a connection pool be very large?
> The database can only execute a limited number of queries in parallel (bounded by cores and I/O). Extra connections consume memory and increase lock and CPU contention without increasing throughput.

> [!question]- What goes wrong if a pooled connection is returned with an open transaction?
> The next user of that connection runs inside someone else's transaction: their changes may be rolled back or committed unexpectedly, and locks held by the open transaction block other sessions.

---
[[dbms-227-permissions-and-transactions-part-2|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-229-rollback|Next →]]

---
course: DBMS
kind: lesson
module: 1
module_name: "Getting Started"
order: 4
title: "Database Systems"
difficulty: Basic
tags: [dbms, dbms-module-1]
status: todo
---
# Database Systems

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 1: Getting Started</span>

> [!abstract] Concept
> A **database** is an organised collection of data. A **Database Management System (DBMS)** is the software that stores it and provides access, security, integrity and recovery. A **database system** is the whole thing: the data, the DBMS, the applications and the users. Systems are classified by **data model**: relational, document, key-value, column-family, graph and more.

## Key Points

- **RDBMS:** tables + SQL + ACID transactions (MySQL, PostgreSQL, Oracle, SQL Server).
- **Document stores:** JSON-like documents (MongoDB).
- **Key-value stores:** simple get/put by key, very fast (Redis, DynamoDB).
- **Wide-column stores:** rows with flexible columns, huge scale (Cassandra, HBase).
- **Graph databases:** nodes and edges for connected data (Neo4j).
- **OLTP** (many small transactions) vs **OLAP** (big analytical scans, often columnar like ClickHouse, BigQuery).

## Example

| Type | Data shape | Strength | Example |
|---|---|---|---|
| Relational | Tables with schema | Joins, ACID, integrity | MySQL, PostgreSQL |
| Document | JSON documents | Flexible schema | MongoDB |
| Key-value | Key → value | Speed, caching | Redis |
| Wide-column | Sparse rows, column families | Write-heavy scale | Cassandra |
| Graph | Nodes + edges | Relationship traversal | Neo4j |

## Interview Questions

> [!question]- Difference between a database and a DBMS?
> A database is the stored data; a DBMS is the software that manages it, handling storage, querying, integrity, concurrency, security and recovery.

> [!question]- When would you choose a NoSQL database over an RDBMS?
> When the data is naturally non-tabular (documents, graphs), the schema changes often, or you need massive horizontal write scale and can accept weaker consistency or fewer joins.

> [!question]- OLTP vs OLAP?
> OLTP handles many short transactions on current data (orders, payments) and is optimised for writes and point lookups. OLAP runs complex aggregate queries over large historical data and is optimised for scans, often with columnar storage.

---
[[dbms-003-how-databases-work|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-005-installation-and-tools|Next →]]

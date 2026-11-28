---
course: DBMS
kind: lesson
module: 4
module_name: "Database Design"
order: 20
title: "Database Design Fundamentals"
difficulty: Core
tags: [dbms, dbms-module-4]
status: todo
---
# Database Design Fundamentals

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 4: Database Design</span>

> [!abstract] Concept
> **Database design** is the process of deciding which tables, columns, keys and relationships will store an application's data. A good design stores each fact **once**, makes invalid data hard to insert, and supports the queries the application needs. Design moves from **requirements** to a **conceptual model** (ER diagram), to a **logical model** (tables and keys), to a **physical model** (types, indexes, storage).

## Key Points

- **Requirements analysis:** what data, what queries, what rules.
- **Conceptual design:** entities, attributes and relationships (ER model), independent of any DBMS.
- **Logical design:** convert to relations, choose keys, normalize.
- **Physical design:** data types, indexes, partitioning for the target DBMS.
- Goals: no redundancy, no anomalies, integrity enforced by the schema, efficient queries.
- Bad design is expensive later: migrations on large live tables are slow and risky.

## Example

```mermaid
flowchart LR
    R[Requirements] --> C[Conceptual model: ER diagram]
    C --> L[Logical model: tables, keys, normalization]
    L --> P[Physical model: types, indexes, partitions]
    P --> I[Implementation: CREATE TABLE ...]
```

## Interview Questions

> [!question]- What are the phases of database design?
> Requirements analysis, conceptual design (ER model), logical design (relational schema and normalization) and physical design (types, indexes, storage choices).

> [!question]- What makes a database design good?
> Each fact is stored once, relationships are explicit through keys, constraints prevent invalid data, there are no update, insert or delete anomalies, and it efficiently supports the required queries.

> [!question]- Why is fixing a bad schema later costly?
> Changing structure on large production tables needs data migrations, application changes and often downtime or complex online-migration tooling.

---
[[dbms-019-dbms-components-and-formal-relational-vocabulary|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-021-importance-raw-data-and-pain|Next →]]

---
course: DBMS
kind: lesson
module: 3
module_name: "DBMS Abstraction and Relational Foundations"
order: 19
title: "DBMS components and formal relational vocabulary"
difficulty: 
tags: [dbms, dbms-module-3]
status: todo
---
# DBMS components and formal relational vocabulary

<span class="badge topic">DBMS</span> <span class="badge topic">Module 3: DBMS Abstraction and Relational Foundations</span>

> [!abstract] Concept
> A DBMS is built from cooperating **components**: a query processor (parser, optimizer, executor), a storage manager (buffer manager, file manager), a transaction manager (concurrency control, logging, recovery) and a catalog of metadata. The **relational model** gives precise names to what we informally call tables, rows and columns: **relation**, **tuple** and **attribute**.

## Key Points

- **Query processor:** DDL interpreter, DML compiler, optimizer, execution engine.
- **Storage manager:** buffer manager, file and index manager, authorization and integrity checks.
- **Transaction manager:** concurrency control (locks, MVCC) + recovery manager (log).
- **Data dictionary (catalog):** metadata about tables, columns, users (MySQL: `information_schema`).
- Vocabulary: relation = table, tuple = row, attribute = column, **domain** = allowed values of an attribute, **degree** = number of attributes, **cardinality** = number of tuples.
- A relation is a **set**: no duplicate tuples and no ordering of rows (SQL tables relax the no-duplicates rule).

## Example

| Formal term | SQL term | In `students(id, name, city)` with 4 rows |
|---|---|---|
| Relation | Table | `students` |
| Tuple | Row | `(1, 'Asha', 'Pune')` |
| Attribute | Column | `city` |
| Domain | Data type / allowed values | `city` ∈ valid city names |
| Degree | Number of columns | 3 |
| Cardinality | Number of rows | 4 |
| Relation schema | Table definition | `students(id, name, city)` |

```mermaid
flowchart TB
    Q[Query processor: parser, optimizer, executor] --> S[Storage manager: buffer, files, indexes]
    Q --> T[Transaction manager: locks / MVCC, log, recovery]
    S --> DISK[(Data files + indexes)]
    T --> LOG[(Write-ahead log)]
    Q --> CAT[(Catalog / data dictionary)]
```

## Interview Questions

> [!question]- Define relation, tuple, attribute, degree and cardinality.
> A relation is a table; a tuple is a row; an attribute is a column; degree is the number of attributes; cardinality is the number of tuples.

> [!question]- What is the data dictionary?
> The catalog of metadata describing the database: tables, columns, types, constraints, indexes, users and privileges. In MySQL it's queryable through information_schema.

> [!question]- What does the transaction manager do?
> It ensures ACID properties: concurrency control keeps simultaneous transactions isolated, and the recovery manager uses the log to undo or redo changes after failures.

---
[[dbms-018-abstraction-schemas-and-data-independence|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-020-database-design-fundamentals|Next →]]

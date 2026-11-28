---
course: DBMS
kind: lesson
module: 17
module_name: "Data Storage, Keys, and Query Optimization"
order: 206
title: "Where Rows Actually Live"
difficulty: Pro
tags: [dbms, dbms-module-17]
status: todo
---
# Where Rows Actually Live

<span class="badge pro">Pro</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 17: Data Storage, Keys, and Query Optimization</span>

> [!abstract] Concept
> In InnoDB, every table **is a B+ tree ordered by its primary key** (the **clustered index**). The leaf pages hold the **complete rows**. Every **secondary index** is another B+ tree whose leaves hold the indexed columns plus the row's **primary key**. Looking up a row by a secondary index is therefore two tree walks: find the PK in the secondary index, then find the row in the clustered index.

## Key Points

- If you don't define a PK, InnoDB uses the first `NOT NULL UNIQUE` index, else a hidden 6-byte row id.
- Leaf pages of the clustered index are linked in PK order → range scans on the PK are sequential.
- Secondary index lookup = **index search → PK → clustered index search** (the extra step is a "bookmark lookup").
- A **covering index** contains every column the query needs, so the second lookup is skipped (`Using index` in EXPLAIN).
- Pages are 16 KB and kept ~15/16 full on sequential inserts; large TEXT/BLOB values move to **overflow pages**.
- Contrast: PostgreSQL stores rows in a **heap**, and all indexes point to the row's physical location (ctid).

## Example

```sql
CREATE TABLE users (
    id    BIGINT PRIMARY KEY,      -- clustered index
    email VARCHAR(100),
    city  VARCHAR(50),
    INDEX idx_city (city)          -- secondary: (city, id)
);

SELECT * FROM users WHERE city = 'Pune';
-- idx_city finds the ids for Pune, then each id is looked up in the clustered index

SELECT id FROM users WHERE city = 'Pune';
-- covered: idx_city already holds city and id
```

```mermaid
flowchart LR
    subgraph SEC["Secondary index idx_city (leaf: city, id)"]
        S1["Mumbai, 7"]
        S2["Pune, 3"]
        S3["Pune, 9"]
    end
    subgraph CL["Clustered index (leaf: full rows, ordered by id)"]
        C1["3, a@x.com, Pune"]
        C2["7, b@x.com, Mumbai"]
        C3["9, c@x.com, Pune"]
    end
    S2 -->|"id = 3"| C1
    S3 -->|"id = 9"| C3
```

## Interview Questions

> [!question]- Where are rows physically stored in InnoDB?
> In the leaf pages of the clustered index, the B+ tree ordered by the primary key. The table data and the primary key index are the same structure.

> [!question]- What do InnoDB secondary index leaves contain?
> The indexed column values plus the primary key of the row. To fetch other columns, InnoDB looks the PK up in the clustered index.

> [!question]- What is a covering index and why is it faster?
> An index that contains all the columns a query needs. The query is answered from the index alone, skipping the extra clustered-index lookup per row; EXPLAIN shows `Using index`.

---
[[dbms-205-storage-keys-and-query-performance|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-207-how-a-b-tree-is-built-with-data|Next →]]

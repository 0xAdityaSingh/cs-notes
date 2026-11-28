---
course: DBMS
kind: lesson
module: 17
module_name: "Data Storage, Keys, and Query Optimization"
order: 208
title: "Why the Wrong Primary Key Can Quietly Destroy You"
difficulty: Pro
tags: [dbms, dbms-module-17]
status: todo
---
# Why the Wrong Primary Key Can Quietly Destroy You

<span class="badge pro">Pro</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 17: Data Storage, Keys, and Query Optimization</span>

> [!abstract] Concept
> In InnoDB the primary key decides **where every row lives** and is **copied into every secondary index**. A random, wide key such as a `CHAR(36)` UUID makes inserts land on random pages (page splits, half-empty pages, poor caching) and bloats every index. A short, monotonically increasing key keeps inserts appending at the right edge of the tree.

## Key Points

- **Random keys** (UUIDv4, hashes) insert all over the tree → frequent **page splits**, ~50–70% page fill, and the whole index must stay in the buffer pool to avoid random I/O.
- **Sequential keys** (AUTO_INCREMENT, UUIDv7, time-ordered ids) always append to the last leaf → pages ~94% full (15/16), hot pages cached.
- **Width matters:** the PK is stored in every secondary index entry. `CHAR(36)` UUID = 36 bytes vs `BIGINT` = 8 bytes.
- Changing a PK value means moving the row and updating every secondary index: PKs should be **immutable**.
- Natural keys (email, phone) are often wide and changeable: use them as `UNIQUE`, not as the PK.
- If you need UUIDs: store them as `BINARY(16)`, prefer time-ordered UUIDv7, or use `UUID_TO_BIN(uuid, 1)` to swap time fields to the front.

## Example

**Index size, 100 million rows, 3 secondary indexes** (each secondary entry ≈ indexed column + PK):

| Primary key | PK bytes | Extra bytes per row across 3 secondary indexes | Total extra |
|---|---|---|---|
| `BIGINT` | 8 | 3 × 8 = 24 | ~2.4 GB |
| `BINARY(16)` UUID | 16 | 3 × 16 = 48 | ~4.8 GB |
| `CHAR(36)` UUID (utf8mb4, 1 byte per char for hex) | 36 | 3 × 36 = 108 | ~10.8 GB |

```mermaid
flowchart LR
    subgraph SEQ["Sequential key: append at the right edge"]
        A1["page full"] --> A2["page full"] --> A3["last page: new rows go here"]
    end
    subgraph RND["Random key: insert anywhere"]
        B1["page 60% full"] --> B2["split!"] --> B3["page 55% full"] --> B4["split!"]
    end
```

```sql
-- prefer
CREATE TABLE orders (
    id          BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    public_id   BINARY(16) NOT NULL UNIQUE,   -- UUID for external use
    customer_id BIGINT NOT NULL,
    INDEX idx_customer (customer_id)          -- stores (customer_id, id): small
);
```

## Interview Questions

> [!question]- Why are random UUID primary keys bad for InnoDB?
> Rows are stored in PK order, so random keys insert into random leaf pages. That causes frequent page splits, half-empty pages and random I/O once the index is bigger than the buffer pool. The wide key is also copied into every secondary index.

> [!question]- How can you use UUIDs without these problems?
> Keep a BIGINT AUTO_INCREMENT primary key and store the UUID in a UNIQUE BINARY(16) column, or use time-ordered UUIDs (UUIDv7, or UUID_TO_BIN(uuid, 1) for UUIDv1) stored as BINARY(16) so inserts stay mostly sequential.

> [!question]- Why shouldn't you use email as a primary key?
> It's wide (inflating every secondary index), it can change (forcing the row to move and all indexes to update), and comparisons on strings are slower. Make it UNIQUE and use a surrogate integer PK.

---
[[dbms-207-how-a-b-tree-is-built-with-data|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-209-index-strategy-at-scale|Next →]]

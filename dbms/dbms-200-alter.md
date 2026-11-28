---
course: DBMS
kind: lesson
module: 16
module_name: "Data Modification and Schema Evolution"
order: 200
title: "ALTER"
difficulty: Core
tags: [dbms, dbms-module-16]
status: todo
---
# ALTER

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 16: Data Modification and Schema Evolution</span>

> [!abstract] Concept
> `ALTER TABLE` changes a table's structure: add, drop, rename or modify columns, add or drop indexes and constraints, rename the table. On large production tables the important question is **how** MySQL performs it: instantly, in place while writes continue, or by copying the whole table.

## Key Points

- `ADD COLUMN`, `DROP COLUMN`, `MODIFY` (change type, keep name), `CHANGE` (rename + type), `RENAME COLUMN`.
- `ADD INDEX` / `DROP INDEX`, `ADD CONSTRAINT ... FOREIGN KEY`, `ADD CHECK`.
- **ALGORITHM=INSTANT** (8.0): metadata only, e.g. adding a column (anywhere since 8.0.29).
- **ALGORITHM=INPLACE**: rebuilds or builds indexes without blocking DML (`LOCK=NONE`), e.g. adding a secondary index.
- **ALGORITHM=COPY**: builds a new table and copies all rows; blocks writes. Changing a column's data type usually needs this.
- Specify `ALGORITHM` and `LOCK` explicitly: MySQL errors out instead of silently doing an expensive copy.
- Huge tables: gh-ost or pt-online-schema-change copy in the background and swap tables at the end.

## Example

```sql
ALTER TABLE users ADD COLUMN phone VARCHAR(20) NULL, ALGORITHM=INSTANT;

ALTER TABLE users ADD INDEX idx_users_created (created_at), ALGORITHM=INPLACE, LOCK=NONE;

ALTER TABLE users RENAME COLUMN name TO full_name;

ALTER TABLE users MODIFY phone VARCHAR(32) NULL;   -- widening VARCHAR within the same length-byte size can be in place

ALTER TABLE orders
    ADD CONSTRAINT fk_orders_user FOREIGN KEY (user_id) REFERENCES users(id);

ALTER TABLE users DROP COLUMN legacy_flag;
```

Safe rollout of a renamed column (**expand / contract**):
```mermaid
flowchart LR
    A["1. Add new column"] --> B["2. App writes both columns"]
    B --> C["3. Backfill old rows in batches"]
    C --> D["4. App reads new column"]
    D --> E["5. Stop writing old column"]
    E --> F["6. Drop old column"]
```

## Interview Questions

> [!question]- MODIFY vs CHANGE vs RENAME COLUMN?
> MODIFY changes a column's definition but keeps its name. CHANGE renames it and requires the full new definition. RENAME COLUMN (MySQL 8) only renames it.

> [!question]- What are INSTANT, INPLACE and COPY in MySQL ALTER TABLE?
> INSTANT changes only metadata (e.g. adding a column). INPLACE works on the existing table and usually allows concurrent DML (e.g. adding an index). COPY creates a new table, copies every row and blocks writes; it's needed for things like changing a column's type.

> [!question]- How do you change a schema on a huge production table without downtime?
> Use online DDL with ALGORITHM=INSTANT or INPLACE, LOCK=NONE when supported; otherwise use gh-ost or pt-online-schema-change; and roll out breaking changes with expand/contract so old and new application versions both work during the migration.

---
[[dbms-199-delete|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-201-truncate|Next →]]

---
course: DBMS
kind: lesson
module: 4
module_name: "Database Design"
order: 24
title: "Schema Design"
difficulty: Core
tags: [dbms, dbms-module-4]
status: todo
---
# Schema Design

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 4: Database Design</span>

> [!abstract] Concept
> **Schema design** turns the conceptual model into concrete tables: choosing tables, column names and types, primary and foreign keys, constraints and naming conventions. A well-designed schema is self-documenting, enforces business rules, and supports the expected queries efficiently.

## Key Points

- Consistent naming: plural or singular table names (pick one), `snake_case`, `<table>_id` for FKs.
- Every table gets a primary key; every relationship gets a foreign key.
- Choose the tightest correct type (`DECIMAL` for money, `DATE` for dates, not strings).
- Put business rules in constraints (`NOT NULL`, `UNIQUE`, `CHECK`).
- Add audit columns where needed: `created_at`, `updated_at`.
- Plan indexes from the query patterns: FKs, frequent filters and sort columns.

## Example

```sql
CREATE TABLE customers (
    id          BIGINT AUTO_INCREMENT PRIMARY KEY,
    email       VARCHAR(120) NOT NULL UNIQUE,
    full_name   VARCHAR(100) NOT NULL,
    created_at  DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE orders (
    id           BIGINT AUTO_INCREMENT PRIMARY KEY,
    customer_id  BIGINT NOT NULL,
    status       ENUM('pending', 'paid', 'shipped', 'cancelled') NOT NULL DEFAULT 'pending',
    total        DECIMAL(12, 2) NOT NULL CHECK (total >= 0),
    placed_at    DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES customers(id),
    INDEX idx_orders_customer_placed (customer_id, placed_at)
);
```

## Interview Questions

> [!question]- What decisions go into schema design?
> Tables and their columns, data types, primary keys, foreign keys and relationships, constraints, naming conventions, and indexes based on query patterns.

> [!question]- Why name foreign keys like customer_id?
> It makes relationships obvious when reading queries and the schema, and keeps joins predictable (orders.customer_id = customers.id).

> [!question]- Should you add indexes during schema design?
> Yes, for known access paths: foreign keys, frequent WHERE and ORDER BY columns. But avoid speculative indexes, since each one slows writes.

---
[[dbms-023-mental-model-first-principle|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-025-entity-and-attributes|Next →]]

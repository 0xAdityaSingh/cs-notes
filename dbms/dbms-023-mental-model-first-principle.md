---
course: DBMS
kind: lesson
module: 4
module_name: "Database Design"
order: 23
title: "Mental Model (First Principle)"
difficulty: Basic
tags: [dbms, dbms-module-4]
status: todo
---
# Mental Model (First Principle)

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 4: Database Design</span>

> [!abstract] Concept
> A useful first-principles mental model: **one table per "thing", one row per instance, one column per single fact about it, and every fact stored in exactly one place.** If you find yourself repeating a value across rows, or putting a list in one column, that's a sign a separate table is missing.

## Key Points

- Ask: *what is this table about?* Every column should describe that thing, and only that thing.
- A row should be identifiable by a key; a column value should depend on **the key, the whole key, and nothing but the key**.
- Lists and repeating groups (`phone1, phone2, phone3`, or `'a,b,c'` in one column) → a child table.
- Facts that change independently belong in separate tables.
- Relationships are just foreign keys (1:N) or junction tables (M:N).
- Denormalize later, deliberately, for measured performance needs, never by accident.

## Example

```mermaid
flowchart TD
    A[New piece of data] --> B{Which thing does it describe?}
    B --> C{Does a table for that thing exist?}
    C -->|No| D[Create a table with a key]
    C -->|Yes| E{Single value per row?}
    D --> E
    E -->|No: list or repeating group| F[Create a child table with a FK]
    E -->|Yes| G[Add a column]
```

## Interview Questions

> [!question]- What does 'the key, the whole key, and nothing but the key' mean?
> Every non-key column must depend on the key (1NF), on the whole of a composite key not part of it (2NF), and on nothing other than the key (3NF, no transitive dependencies).

> [!question]- Why is storing comma-separated values in a column a design smell?
> It breaks atomicity: you can't index, constrain, join on or update individual values easily. A child table with one row per value is the relational way.

> [!question]- When is denormalization acceptable?
> When measured read performance requires it and you accept the cost of keeping redundant copies consistent, e.g. reporting tables, caches or precomputed counters.

---
[[dbms-022-core-concepts-overview|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-024-schema-design|Next →]]

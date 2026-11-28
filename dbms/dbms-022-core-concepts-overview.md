---
course: DBMS
kind: lesson
module: 4
module_name: "Database Design"
order: 22
title: "Core Concepts (Overview)"
difficulty: Basic
tags: [dbms, dbms-module-4]
status: todo
---
# Core Concepts (Overview)

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 4: Database Design</span>

> [!abstract] Concept
> Database design uses a small set of core concepts: **entities** (things you store data about), **attributes** (their properties), **relationships** (how entities are connected), **keys** (how rows are identified and linked), **constraints** (rules) and **normalization** (removing redundancy). The rest of this module goes through each in depth.

## Key Points

- **Entity:** a real-world thing or concept, e.g. Customer, Order, Product.
- **Attribute:** a property of an entity, e.g. name, price.
- **Relationship:** an association, e.g. Customer *places* Order.
- **Cardinality:** how many: one-to-one, one-to-many, many-to-many.
- **Keys:** primary, candidate, foreign, composite, surrogate.
- **Normalization:** organise tables to avoid redundancy and anomalies (1NF, 2NF, 3NF, BCNF).

## Example

```mermaid
erDiagram
    CUSTOMER ||--o{ ORDER : places
    ORDER ||--|{ ORDER_ITEM : contains
    PRODUCT ||--o{ ORDER_ITEM : "is in"
    CUSTOMER {
        int id PK
        string name
        string email
    }
    ORDER {
        int id PK
        int customer_id FK
        date placed_on
    }
    ORDER_ITEM {
        int order_id PK
        int product_id PK
        int quantity
    }
    PRODUCT {
        int id PK
        string name
        decimal price
    }
```

## Interview Questions

> [!question]- What is an entity versus an attribute?
> An entity is a thing with independent existence you store data about (Customer); an attribute is a property describing it (customer name).

> [!question]- How is a many-to-many relationship stored in tables?
> With a junction (associative) table holding foreign keys to both sides, e.g. order_items(order_id, product_id, quantity).

> [!question]- What is the purpose of normalization?
> To organise data so each fact is stored once, removing redundancy and the update, insert and delete anomalies it causes.

---
[[dbms-021-importance-raw-data-and-pain|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-023-mental-model-first-principle|Next →]]

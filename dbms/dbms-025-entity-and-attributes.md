---
course: DBMS
kind: lesson
module: 4
module_name: "Database Design"
order: 25
title: "Entity and Attributes"
difficulty: Basic
tags: [dbms, dbms-module-4]
status: todo
---
# Entity and Attributes

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 4: Database Design</span>

> [!abstract] Concept
> An **entity** is a thing you store data about; an **entity set** is all things of that type (all customers). An **attribute** is a property of an entity. Attributes come in several kinds (simple vs composite, single-valued vs multivalued, stored vs derived, key attributes), and each kind maps to tables differently.

## Key Points

- **Simple** (atomic) attribute: `age`. **Composite:** `address` = street + city + pin, store as separate columns.
- **Single-valued:** `date_of_birth`. **Multivalued:** `phone_numbers`, store in a separate table.
- **Stored vs derived:** store `date_of_birth`, derive `age` when queried (or use a generated column).
- **Key attribute:** uniquely identifies the entity (underlined in ER diagrams).
- **Weak entity:** can't be identified on its own; depends on an owner entity (e.g. `order_item` depends on `order`).
- **Strong entity:** has its own key.

## Example

```mermaid
erDiagram
    EMPLOYEE ||--o{ EMPLOYEE_PHONE : has
    EMPLOYEE {
        int id PK "key attribute"
        string first_name "composite name: part 1"
        string last_name "composite name: part 2"
        date date_of_birth "stored"
        string city "part of composite address"
    }
    EMPLOYEE_PHONE {
        int employee_id PK "multivalued attribute table"
        string phone PK
    }
```

```sql
-- derived attribute: compute age instead of storing it
SELECT first_name, TIMESTAMPDIFF(YEAR, date_of_birth, CURDATE()) AS age
FROM employee;
```

## Interview Questions

> [!question]- How do you store a multivalued attribute like phone numbers?
> In a separate table with a foreign key to the entity, one row per value, e.g. employee_phone(employee_id, phone).

> [!question]- What is a derived attribute?
> An attribute computed from others, like age from date_of_birth. It's usually computed at query time rather than stored, to avoid going stale.

> [!question]- What is a weak entity?
> An entity that can't be uniquely identified by its own attributes and depends on an owner entity; its key combines the owner's key with a partial key (e.g. order_id + line_number).

---
[[dbms-024-schema-design|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-026-relationships-cardinality-and-optionality|Next →]]

---
course: DBMS
kind: lesson
module: 3
module_name: "DBMS Abstraction and Relational Foundations"
order: 18
title: "Abstraction, schemas and data independence"
difficulty: 
tags: [dbms, dbms-module-3]
status: todo
---
# Abstraction, schemas and data independence

<span class="badge topic">DBMS</span> <span class="badge topic">Module 3: DBMS Abstraction and Relational Foundations</span>

> [!abstract] Concept
> A DBMS hides storage details behind **three levels of abstraction**: the **physical (internal) level** describes how data is stored on disk, the **logical (conceptual) level** describes what data exists and how it's related (tables, keys), and the **view (external) level** describes what each user or application sees. Separating them gives **data independence**: you can change one level without rewriting the levels above it.

## Key Points

- **Physical level:** files, pages, indexes, compression.
- **Logical level:** tables, columns, types, constraints: the **schema**.
- **View level:** customised subsets (views) for different users.
- **Schema** = the structure (rarely changes); **instance** = the data at a moment (changes constantly).
- **Physical data independence:** change storage (add an index, move files) without changing the logical schema or apps.
- **Logical data independence:** change the logical schema (add a column, split a table) without breaking views and apps. Harder to achieve.

## Example

![[layers-4e41dfa3.svg]]

```mermaid
flowchart TB
    V1["View: HR sees name, salary"] --> L
    V2["View: Directory sees name, phone"] --> L
    L["Logical schema: employees(id, name, phone, salary, dept_id)"] --> P["Physical: InnoDB clustered index, 16 KB pages"]
```

## Interview Questions

> [!question]- What are the three levels of data abstraction?
> Physical (how data is stored), logical or conceptual (what data and relationships exist) and view or external (what particular users see).

> [!question]- What is the difference between a schema and an instance?
> A schema is the database's structure (tables, columns, constraints); an instance is the actual data stored at a particular moment.

> [!question]- Physical vs logical data independence?
> Physical independence: changing storage structures doesn't affect the logical schema. Logical independence: changing the logical schema doesn't affect external views or applications. Logical independence is harder to achieve.

---
[[dbms-017-indexing-in-sql|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-019-dbms-components-and-formal-relational-vocabulary|Next →]]

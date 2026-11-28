---
course: DBMS
kind: lesson
module: 5
module_name: "ER Modeling and Formal Database Design"
order: 29
title: "Design Based on Requirements"
difficulty: 
tags: [dbms, dbms-module-5]
status: todo
---
# Design Based on Requirements

<span class="badge topic">DBMS</span> <span class="badge topic">Module 5: ER Modeling and Formal Database Design</span>

> [!abstract] Concept
> Real design starts from **requirements written in plain language**. The technique: read the requirements and mark **nouns** (candidate entities and attributes), **verbs** (candidate relationships) and **quantity words** ("each", "many", "at most one") which give cardinality and participation. Then draw the ER diagram and convert it to tables.

## Key Points

- Nouns → entities or attributes (if it has its own properties, it's an entity).
- Verbs → relationships (places, teaches, belongs to).
- "Each X has exactly one Y" → mandatory, cardinality 1; "may have many" → optional, many.
- Write down business rules that become constraints (unique email, positive price).
- List the important queries; they influence keys and indexes.
- Validate the model by walking through each use case against the diagram.

## Example

**Requirements:** *A library has members and books. Each book can have several copies. A member can borrow many copies; each loan records the borrow date and due date. A copy can be on at most one active loan at a time. Members must have a unique email.*

```mermaid
erDiagram
    MEMBER ||--o{ LOAN : makes
    BOOK ||--|{ COPY : "has copies"
    COPY ||--o{ LOAN : "is borrowed in"
    MEMBER {
        int id PK
        string email UK
        string name
    }
    BOOK {
        int id PK
        string isbn UK
        string title
    }
    COPY {
        int id PK
        int book_id FK
        string shelf
    }
    LOAN {
        int id PK
        int member_id FK
        int copy_id FK
        date borrowed_on
        date due_on
        date returned_on
    }
```

The "at most one active loan per copy" rule needs more than a plain FK: enforce it with a unique index on an expression or generated column (active loans only), or in a transaction that checks first.

## Interview Questions

> [!question]- How do you identify entities from a requirements document?
> Look for nouns that have their own attributes and independent existence (member, book). Nouns that only describe something else are attributes (email, title).

> [!question]- Why is COPY a separate entity from BOOK?
> A book (title, ISBN) can have many physical copies, each with its own location and loan history, so copies are a 1:N child of book.

> [!question]- How would you enforce 'a copy can be on at most one active loan'?
> In MySQL, add a generated column that equals copy_id only while returned_on IS NULL (NULL otherwise) and put a UNIQUE index on it. Multiple NULLs are allowed, so only active loans are constrained.

---
[[dbms-028-normalisation-and-their-forms|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-030-choose-keys-from-business-rules|Next →]]

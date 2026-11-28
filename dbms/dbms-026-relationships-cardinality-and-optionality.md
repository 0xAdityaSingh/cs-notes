---
course: DBMS
kind: lesson
module: 4
module_name: "Database Design"
order: 26
title: "Relationships, Cardinality and Optionality"
difficulty: Core
tags: [dbms, dbms-module-4]
status: todo
---
# Relationships, Cardinality and Optionality

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 4: Database Design</span>

> [!abstract] Concept
> A **relationship** connects entities. Its **cardinality** says how many instances can be linked: **one-to-one (1:1)**, **one-to-many (1:N)** or **many-to-many (M:N)**. Its **optionality (participation)** says whether an entity **must** take part (mandatory, total) or **may** (optional, partial). Together they decide where foreign keys go and whether they can be `NULL`.

## Key Points

- **1:1** (person–passport): FK with a `UNIQUE` constraint on either side.
- **1:N** (customer–orders): FK on the **many** side (`orders.customer_id`).
- **M:N** (students–courses): a **junction table** with two FKs and a composite PK.
- Mandatory participation → FK `NOT NULL`; optional → FK nullable.
- Relationships can have attributes (`enrolled_on`, `grade`), which go in the junction table.
- Crow's-foot notation: `||` exactly one, `|o` zero or one, `}|` one or more, `}o` zero or more.

## Example

```mermaid
erDiagram
    PERSON ||--o| PASSPORT : "has (1:1, optional)"
    CUSTOMER ||--o{ ORDER : "places (1:N)"
    STUDENT }o--o{ COURSE : "enrolls in (M:N)"
```

The M:N relationship becomes a junction table:

```sql
CREATE TABLE enrollments (
    student_id  INT NOT NULL,
    course_id   INT NOT NULL,
    enrolled_on DATE NOT NULL,
    grade       CHAR(2),
    PRIMARY KEY (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES students(id),
    FOREIGN KEY (course_id) REFERENCES courses(id)
);
```

## Interview Questions

> [!question]- Where does the foreign key go in a one-to-many relationship?
> On the 'many' side: each order row stores customer_id referencing the customer.

> [!question]- How do you implement a many-to-many relationship?
> With a junction table containing foreign keys to both tables, usually with a composite primary key on the two FKs, plus any relationship attributes.

> [!question]- What's the difference between cardinality and participation?
> Cardinality is the maximum number of related instances (1 or many); participation (optionality) is the minimum, i.e. whether the relationship is mandatory or optional.

---
[[dbms-025-entity-and-attributes|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-027-everything-about-keys|Next →]]

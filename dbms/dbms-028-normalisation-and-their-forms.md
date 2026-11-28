---
course: DBMS
kind: lesson
module: 4
module_name: "Database Design"
order: 28
title: "Normalisation and their Forms"
difficulty: Core
tags: [dbms, dbms-module-4]
status: todo
---
# Normalisation and their Forms

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 4: Database Design</span>

> [!abstract] Concept
> **Normalization** decomposes tables step by step to remove redundancy and anomalies, guided by **functional dependencies** (FDs): `X → Y` means a value of X determines exactly one value of Y. Each **normal form** removes one kind of problematic dependency: **1NF** (atomic values), **2NF** (no partial dependency), **3NF** (no transitive dependency), **BCNF** (every determinant is a candidate key).

## Key Points

- **1NF:** each cell holds a single atomic value; no repeating groups.
- **2NF:** 1NF + no non-key attribute depends on only *part* of a composite key.
- **3NF:** 2NF + no non-key attribute depends on another non-key attribute (no transitive dependency).
- **BCNF:** for every non-trivial FD `X → Y`, X is a super key (stricter than 3NF).
- **4NF** removes multivalued dependencies; **5NF** join dependencies (rare in practice).
- Decompositions must be **lossless** (join gives back the original) and ideally **dependency-preserving**.

## Example

**Unnormalized** `enrollment(student_id, student_name, course_id, course_name, instructor, instructor_phone)` with key (student_id, course_id).

Functional dependencies:
- `student_id → student_name`  (partial: depends on part of the key) → violates **2NF**
- `course_id → course_name, instructor` (partial) → violates **2NF**
- `instructor → instructor_phone` (transitive through course) → violates **3NF**

**After normalizing to 3NF:**

```mermaid
erDiagram
    STUDENT ||--o{ ENROLLMENT : has
    COURSE ||--o{ ENROLLMENT : has
    INSTRUCTOR ||--o{ COURSE : teaches
    STUDENT {
        int student_id PK
        string student_name
    }
    COURSE {
        int course_id PK
        string course_name
        int instructor_id FK
    }
    INSTRUCTOR {
        int instructor_id PK
        string phone
    }
    ENROLLMENT {
        int student_id PK
        int course_id PK
    }
```

## Interview Questions

> [!question]- Explain 1NF, 2NF and 3NF.
> 1NF: atomic values, no repeating groups. 2NF: in 1NF and every non-key attribute depends on the whole primary key (no partial dependency). 3NF: in 2NF and no non-key attribute depends on another non-key attribute (no transitive dependency).

> [!question]- What is the difference between 3NF and BCNF?
> 3NF allows a dependency X → A if A is a prime attribute (part of some candidate key); BCNF requires the left side X of every non-trivial dependency to be a super key, with no exception.

> [!question]- Is a relation with a single-column primary key automatically in 2NF?
> Yes, if it's in 1NF: partial dependencies are only possible when the key has more than one column.

---
[[dbms-027-everything-about-keys|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-029-design-based-on-requirements|Next →]]

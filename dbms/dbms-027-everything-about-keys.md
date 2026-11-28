---
course: DBMS
kind: lesson
module: 4
module_name: "Database Design"
order: 27
title: "Everything About Keys"
difficulty: Core
tags: [dbms, dbms-module-4]
status: todo
---
# Everything About Keys

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 4: Database Design</span>

> [!abstract] Concept
> **Keys** identify rows and link tables. A **super key** is any set of columns that uniquely identifies rows. A **candidate key** is a *minimal* super key. One candidate key is chosen as the **primary key**; the others are **alternate keys**. A **foreign key** references a key in another table. **Composite**, **surrogate** and **natural** keys describe how a key is formed.

## Key Points

- **Super key:** any unique column set, e.g. `{id}`, `{id, name}`, `{email}`.
- **Candidate key:** minimal super key: remove any column and it's no longer unique.
- **Primary key:** the chosen candidate key; not null, one per table.
- **Alternate key:** a candidate key not chosen as PK, usually enforced with `UNIQUE`.
- **Composite key:** made of two or more columns.
- **Foreign key:** references another table's key. **Surrogate:** generated id. **Natural:** real-world identifier.

## Example

`students(roll_no, email, aadhaar, name)` where roll_no, email and aadhaar are each unique:

| Key type | Examples |
|---|---|
| Super keys | {roll_no}, {email}, {aadhaar}, {roll_no, name}, {email, aadhaar}, ... |
| Candidate keys | {roll_no}, {email}, {aadhaar} |
| Primary key | {roll_no} |
| Alternate keys | {email}, {aadhaar} |

```sql
CREATE TABLE students (
    roll_no  INT PRIMARY KEY,
    email    VARCHAR(120) NOT NULL UNIQUE,   -- alternate key
    aadhaar  CHAR(12) NOT NULL UNIQUE,       -- alternate key
    name     VARCHAR(60) NOT NULL
);
```

## Interview Questions

> [!question]- Super key vs candidate key?
> A super key is any set of attributes that uniquely identifies tuples; a candidate key is a minimal super key, with no proper subset that's still unique.

> [!question]- How many primary keys and candidate keys can a table have?
> Exactly one primary key, but any number of candidate keys; the ones not chosen as primary key are alternate keys.

> [!question]- If a relation R(A, B, C, D) has candidate key {A, B}, how many super keys are there?
> Any superset of {A, B}: choose any subset of {C, D} to add, so 2² = 4 super keys: AB, ABC, ABD, ABCD.

---
[[dbms-026-relationships-cardinality-and-optionality|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-028-normalisation-and-their-forms|Next →]]

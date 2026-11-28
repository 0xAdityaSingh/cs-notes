---
course: DBMS
kind: lesson
module: 5
module_name: "ER Modeling and Formal Database Design"
order: 30
title: "Choose Keys from Business Rules"
difficulty: 
tags: [dbms, dbms-module-5]
status: todo
---
# Choose Keys from Business Rules

<span class="badge topic">DBMS</span> <span class="badge topic">Module 5: ER Modeling and Formal Database Design</span>

> [!abstract] Concept
> Keys should come from **business rules**, not habit. Ask: *what makes two records the same thing in the real world?* That gives the **natural candidate keys** to enforce with `UNIQUE`. Then decide whether the **primary key** is that natural key or a **surrogate** id, based on stability, size and whether the value can ever change.

## Key Points

- Find the business identity: "no two users share an email" → `UNIQUE(email)`.
- "A student can enroll in a course only once" → `PRIMARY KEY (student_id, course_id)` or `UNIQUE`.
- Prefer a **surrogate PK** when natural keys are long, composite, or can change (emails, names).
- Still enforce natural keys with `UNIQUE`, or duplicates slip in behind the surrogate.
- Natural keys that never change and are short (ISO country code) make fine PKs.
- Time-dependent rules (one *active* subscription per user) need partial/filtered uniqueness tricks.

## Example

| Business rule | Key decision |
|---|---|
| Each user has a unique email (can change) | Surrogate `id` PK + `UNIQUE(email)` |
| Country identified by ISO code | Natural PK `code CHAR(2)` |
| Student enrolls once per course per term | `PRIMARY KEY (student_id, course_id, term)` |
| Order line numbered within an order | `PRIMARY KEY (order_id, line_no)` |
| Invoice numbers must be unique per company | `UNIQUE (company_id, invoice_no)` |

```sql
CREATE TABLE users (
    id    BIGINT AUTO_INCREMENT PRIMARY KEY,   -- stable surrogate
    email VARCHAR(120) NOT NULL,
    UNIQUE KEY uq_users_email (email)          -- business identity still enforced
);
```

## Interview Questions

> [!question]- Why keep a UNIQUE constraint on the natural key even with a surrogate PK?
> The surrogate key is always unique by construction, so without a UNIQUE on the business identifier, duplicate real-world entities (two rows for the same email) can be inserted.

> [!question]- When is a natural key a good primary key?
> When it's guaranteed unique, never changes, is short, and is always known at insert time, e.g. ISO country or currency codes.

> [!question]- How would you model 'invoice numbers are unique per company'?
> Add a composite unique key on (company_id, invoice_no); invoice_no alone may repeat across companies.

---
[[dbms-029-design-based-on-requirements|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-031-interview-exercise|Next →]]

---
course: DBMS
kind: lesson
module: 1
module_name: "Getting Started"
order: 2
title: "Why SQL Exists"
difficulty: Basic
tags: [dbms, dbms-module-1]
status: todo
---
# Why SQL Exists

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 1: Getting Started</span>

> [!abstract] Concept
> Before databases, applications stored data in **flat files** and each program wrote its own code to read, search and update them. That led to duplicated data, inconsistent copies, painful queries and no safe way for many users to update data at once. **SQL and relational databases** exist to give one shared, consistent, queryable store with a single standard language.

## Key Points

- **Data redundancy and inconsistency:** the same customer stored in many files, updated in some but not others.
- **Hard ad-hoc queries:** every new question needed a new program.
- **No integrity rules:** nothing stopped invalid data (negative age, orphan orders).
- **Concurrency problems:** two users editing the same file could overwrite each other.
- **No crash safety:** a failure mid-update left files half-written.
- Relational model (E. F. Codd, 1970) + SQL (IBM, 1970s) solved these with tables, constraints, transactions and a standard query language.

## Example

```mermaid
flowchart LR
    subgraph Before["File-based systems"]
        A1[Billing app] --> F1[(customers_billing.csv)]
        A2[Shipping app] --> F2[(customers_shipping.csv)]
    end
    subgraph After["Database + SQL"]
        B1[Billing app] -->|SQL| DB[(One shared database)]
        B2[Shipping app] -->|SQL| DB
    end
```

## Interview Questions

> [!question]- What problems of file-based systems do databases solve?
> Redundancy and inconsistency, difficulty answering new questions, lack of integrity constraints, unsafe concurrent access, poor security, and no recovery after crashes.

> [!question]- Who proposed the relational model?
> Edgar F. Codd at IBM, in 1970. SQL grew out of IBM's System R project in the 1970s.

> [!question]- Why did SQL become a standard?
> One declarative language works across many products and applications, so skills, tools and queries transfer, and it was standardised by ANSI (1986) and ISO.

---
[[dbms-001-introduction-to-sql|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-003-how-databases-work|Next →]]

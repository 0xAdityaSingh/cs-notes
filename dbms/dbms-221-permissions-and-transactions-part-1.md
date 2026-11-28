---
course: DBMS
kind: lesson
module: 21
module_name: "Transactions and Access Control"
order: 221
title: "Permissions and Transactions Part-1"
difficulty: Core
tags: [dbms, dbms-module-21]
status: todo
---
# Permissions and Transactions Part-1

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 21: Transactions and Access Control</span>

> [!abstract] Concept
> A production database is shared by many users and applications, so two questions matter on every request: **is this user allowed to do this?** (**access control**: users, privileges, roles) and **does this group of changes happen completely or not at all?** (**transactions**). This part covers the first; Part 2 covers transactions.

## Key Points

- A MySQL account is `'user'@'host'`: the same name from different hosts is a different account.
- **Privileges** control actions: SELECT, INSERT, UPDATE, DELETE, CREATE, DROP, ALTER, INDEX, EXECUTE, GRANT OPTION, etc.
- Privilege levels: **global** (`*.*`), **database** (`db.*`), **table**, **column**, **routine**.
- **Roles** (MySQL 8.0+) bundle privileges so you grant a role instead of many privileges per user.
- **Principle of least privilege:** each app/user gets only what it needs (e.g. the web app gets no DROP).
- Manage with `CREATE USER`, `GRANT`, `REVOKE`, `ALTER USER`, `SHOW GRANTS`.

## Example

```mermaid
flowchart LR
    U1["'app'@'10.0.%'"] --> R1[role: app_rw]
    U2["'analyst'@'%'"] --> R2[role: read_only]
    R1 --> P1["SELECT, INSERT, UPDATE, DELETE on shop.*"]
    R2 --> P2["SELECT on shop.*"]
```

## Interview Questions

> [!question]- What identifies a MySQL account?
> A user name plus a host pattern, written 'user'@'host'. The same user name connecting from a different host matches a different account with its own password and privileges.

> [!question]- What is the principle of least privilege?
> Give each user or application only the minimum privileges needed for its job, so that a compromised or buggy client can do limited damage.

> [!question]- At what levels can privileges be granted in MySQL?
> Global (*.*), database (db.*), table (db.tbl), column (specific columns of a table) and stored routine level.

---
[[dbms-220-parameterized-queries-and-sql-injection|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-222-privileges-and-roles|Next →]]

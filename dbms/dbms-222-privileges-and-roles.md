---
course: DBMS
kind: lesson
module: 21
module_name: "Transactions and Access Control"
order: 222
title: "Privileges and Roles"
difficulty: Core
tags: [dbms, dbms-module-21]
status: todo
---
# Privileges and Roles

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 21: Transactions and Access Control</span>

> [!abstract] Concept
> A **privilege** is a permission to perform a specific action on a specific object. A **role** is a **named collection of privileges** that can be granted to many users; changing the role changes all its users at once. MySQL 8.0 added roles; before that, privileges were granted to each user individually.

## Key Points

- Data privileges: `SELECT`, `INSERT`, `UPDATE`, `DELETE`.
- Structure privileges: `CREATE`, `ALTER`, `DROP`, `INDEX`, `CREATE VIEW`, `TRIGGER`.
- Admin privileges: `CREATE USER`, `GRANT OPTION`, `PROCESS`, `SUPER` (deprecated in favour of dynamic privileges like `SYSTEM_VARIABLES_ADMIN`).
- Create a role: `CREATE ROLE 'read_only';` then `GRANT SELECT ON shop.* TO 'read_only';`.
- Assign: `GRANT 'read_only' TO 'alice'@'%';`.
- Roles must be **activated**: `SET DEFAULT ROLE ALL TO 'alice'@'%';` (or `SET ROLE` per session, or `activate_all_roles_on_login`).

## Example

```sql
CREATE ROLE 'read_only', 'app_rw';

GRANT SELECT ON shop.* TO 'read_only';
GRANT SELECT, INSERT, UPDATE, DELETE ON shop.* TO 'app_rw';

CREATE USER 'analyst'@'%' IDENTIFIED BY 'S3cure!pass';
CREATE USER 'web'@'10.0.%' IDENTIFIED BY 'An0ther!pass';

GRANT 'read_only' TO 'analyst'@'%';
GRANT 'app_rw'    TO 'web'@'10.0.%';

SET DEFAULT ROLE ALL TO 'analyst'@'%', 'web'@'10.0.%';

SHOW GRANTS FOR 'web'@'10.0.%' USING 'app_rw';
```

## Interview Questions

> [!question]- What is a role in MySQL?
> A named set of privileges that can be granted to users. Users get the role's privileges once it's activated, and changing the role updates all its members.

> [!question]- Why must roles be activated in MySQL?
> Granted roles are inactive by default in a session. You set them as default roles (SET DEFAULT ROLE), activate them with SET ROLE, or enable activate_all_roles_on_login.

> [!question]- Why prefer roles over granting privileges to each user?
> Roles centralise permission management: onboarding, offboarding and changing what a job function can do are single operations, reducing mistakes and privilege drift.

---
[[dbms-221-permissions-and-transactions-part-1|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-223-grants|Next →]]

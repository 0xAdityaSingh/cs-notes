---
course: DBMS
kind: lesson
module: 21
module_name: "Transactions and Access Control"
order: 226
title: "REVOKE"
difficulty: Core
tags: [dbms, dbms-module-21]
status: todo
---
# REVOKE

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 21: Transactions and Access Control</span>

> [!abstract] Concept
> `REVOKE` removes privileges or roles from an account; it is the mirror of `GRANT`. To remove an account entirely, use `DROP USER`.

## Key Points

- `REVOKE INSERT, UPDATE ON shop.* FROM 'u'@'%';`: remove specific privileges.
- `REVOKE ALL PRIVILEGES, GRANT OPTION FROM 'u'@'%';`: strip everything.
- `REVOKE 'app_rw' FROM 'u'@'%';`: remove a role.
- You must revoke at the **same level** it was granted: a database-level grant isn't removed by a table-level REVOKE.
- Effects apply to **new statements immediately**; a database a session has already `USE`d keeps database-level privileges for that session until reconnect.
- Check the result with `SHOW GRANTS FOR 'u'@'%';`.

## Example

```sql
-- Analyst should no longer modify data
REVOKE INSERT, UPDATE, DELETE ON shop.* FROM 'analyst'@'%';

-- Remove the role from a contractor
REVOKE 'app_rw' FROM 'contractor'@'%';

-- Offboarding: remove everything, then the account
REVOKE ALL PRIVILEGES, GRANT OPTION FROM 'bob'@'%';
DROP USER 'bob'@'%';
```

## Interview Questions

> [!question]- What's the difference between REVOKE and DROP USER?
> REVOKE removes privileges or roles but keeps the account; DROP USER deletes the account and all its privileges.

> [!question]- Why didn't REVOKE SELECT ON shop.orders remove a user's access to orders?
> The access was probably granted at a higher level (e.g. shop.* or *.*). Privileges must be revoked at the same level they were granted.

> [!question]- Does REVOKE affect already-connected sessions?
> Table, column and routine privilege changes apply to the next statement. Global and database-level changes may only fully apply when the client reconnects or changes database.

---
[[dbms-225-alter-user|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-227-permissions-and-transactions-part-2|Next →]]

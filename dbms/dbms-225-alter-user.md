---
course: DBMS
kind: lesson
module: 21
module_name: "Transactions and Access Control"
order: 225
title: "ALTER USER"
difficulty: Core
tags: [dbms, dbms-module-21]
status: todo
---
# ALTER USER

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 21: Transactions and Access Control</span>

> [!abstract] Concept
> `ALTER USER` changes an **existing account's properties**: password, authentication plugin, password expiry and reuse policy, account locking, resource limits and TLS requirements. It's how DBAs enforce credential hygiene.

## Key Points

- Change password: `ALTER USER 'u'@'%' IDENTIFIED BY 'new';` (users can change their own with `ALTER USER USER() IDENTIFIED BY ...`).
- Expire: `PASSWORD EXPIRE`, `PASSWORD EXPIRE INTERVAL 90 DAY`, `PASSWORD EXPIRE NEVER`.
- Reuse policy: `PASSWORD HISTORY 5`, `PASSWORD REUSE INTERVAL 365 DAY`.
- Lock out: `ACCOUNT LOCK` / `ACCOUNT UNLOCK`; `FAILED_LOGIN_ATTEMPTS 3 PASSWORD_LOCK_TIME 1`.
- Require TLS: `REQUIRE SSL` (or `REQUIRE X509`).
- Resource limits: `WITH MAX_QUERIES_PER_HOUR 1000 MAX_USER_CONNECTIONS 10`.
- MySQL 8 default auth plugin: `caching_sha2_password`.

## Example

```sql
ALTER USER 'analyst'@'%'
  IDENTIFIED BY 'N3w!Passw0rd'
  PASSWORD EXPIRE INTERVAL 90 DAY
  PASSWORD HISTORY 5
  FAILED_LOGIN_ATTEMPTS 3 PASSWORD_LOCK_TIME 1
  REQUIRE SSL;

-- Disable a departed employee's account without deleting it
ALTER USER 'bob'@'%' ACCOUNT LOCK;

-- Cap a reporting account's load
ALTER USER 'report'@'%' WITH MAX_USER_CONNECTIONS 5;
```

## Interview Questions

> [!question]- How do you force a user to change their password at next login?
> ALTER USER 'u'@'host' PASSWORD EXPIRE; the next session is restricted until the user sets a new password.

> [!question]- Why lock an account instead of dropping it?
> ACCOUNT LOCK blocks logins immediately while keeping the account, its grants and ownership references intact for auditing or later reactivation.

> [!question]- How can you protect against brute-force password guessing at the database level?
> Use FAILED_LOGIN_ATTEMPTS n PASSWORD_LOCK_TIME d to temporarily lock the account after repeated failures, plus strong passwords and network restrictions on the host part.

---
[[dbms-224-grant-all-and-with-grant-option|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-226-revoke|Next →]]

---
course: DBMS
kind: lesson
module: 21
module_name: "Transactions and Access Control"
order: 224
title: "GRANT ALL and WITH GRANT OPTION"
difficulty: Core
tags: [dbms, dbms-module-21]
status: todo
---
# GRANT ALL and WITH GRANT OPTION

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 21: Transactions and Access Control</span>

> [!abstract] Concept
> `GRANT ALL PRIVILEGES` gives every privilege available at the given level (except `GRANT OPTION`). `WITH GRANT OPTION` lets the recipient **pass their privileges on** to other users. Both are powerful and should be used sparingly.

## Key Points

- `GRANT ALL ON shop.* TO 'admin'@'localhost';`: everything on the `shop` database.
- `GRANT ALL ON *.*` makes a near-superuser; reserve it for DBAs.
- `ALL` does **not** include `GRANT OPTION`; add `WITH GRANT OPTION` explicitly.
- A user with GRANT OPTION can grant **only the privileges they hold** themselves.
- Revoking from a grantor doesn't automatically revoke what they already granted to others in MySQL: audit with `SHOW GRANTS`.
- Prefer specific privileges and roles over ALL in application accounts.

## Example

```sql
-- Team lead fully manages the analytics database and can onboard teammates
CREATE USER 'lead'@'%' IDENTIFIED BY 'L3ad!pass';
GRANT ALL PRIVILEGES ON analytics.* TO 'lead'@'%' WITH GRANT OPTION;

-- Later, connected as 'lead':
GRANT SELECT ON analytics.* TO 'intern'@'%';   -- allowed
GRANT SELECT ON shop.*      TO 'intern'@'%';   -- error: lead has no privileges on shop
```

## Interview Questions

> [!question]- Does GRANT ALL include the ability to grant privileges to others?
> No. GRANT OPTION is separate and must be given with WITH GRANT OPTION.

> [!question]- What can a user with GRANT OPTION grant?
> Only privileges they themselves hold, at the levels they hold them.

> [!question]- Why is GRANT ALL ON *.* risky for an application account?
> It allows dropping databases, creating users and changing server settings. If the application is compromised (e.g. via SQL injection), the attacker gets full control of the server.

---
[[dbms-223-grants|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-225-alter-user|Next →]]

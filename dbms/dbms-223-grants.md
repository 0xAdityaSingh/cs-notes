---
course: DBMS
kind: lesson
module: 21
module_name: "Transactions and Access Control"
order: 223
title: "GRANTS"
difficulty: Core
tags: [dbms, dbms-module-21]
status: todo
---
# GRANTS

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 21: Transactions and Access Control</span>

> [!abstract] Concept
> `GRANT` gives privileges (or roles) to an account. Its form is `GRANT privileges ON object TO account`. You can be as broad as all databases or as narrow as specific columns of one table.

## Key Points

- `GRANT SELECT ON shop.* TO 'u'@'%';`: every table in `shop`.
- `GRANT SELECT, UPDATE ON shop.orders TO 'u'@'%';`: one table.
- `GRANT SELECT (id, name) ON shop.customers TO 'u'@'%';`: specific columns only.
- `GRANT EXECUTE ON PROCEDURE shop.seed_orders TO 'u'@'%';`: a routine.
- MySQL 8 no longer creates users implicitly in GRANT: run `CREATE USER` first.
- `SHOW GRANTS FOR 'u'@'%';` lists what an account has. Privileges take effect immediately (no `FLUSH PRIVILEGES` needed when using GRANT).

## Example

```sql
CREATE USER 'support'@'%' IDENTIFIED BY 'Supp0rt!pass';

-- Support staff can read customers but only see non-sensitive columns
GRANT SELECT (id, name, city) ON shop.customers TO 'support'@'%';

-- and can update order status, nothing else on orders
GRANT SELECT, UPDATE (status) ON shop.orders TO 'support'@'%';

SHOW GRANTS FOR 'support'@'%';
```

| Scope | Syntax |
|---|---|
| Global | `ON *.*` |
| Database | `ON shop.*` |
| Table | `ON shop.orders` |
| Column | `SELECT (col1, col2) ON shop.orders` |
| Routine | `EXECUTE ON PROCEDURE shop.p` |

## Interview Questions

> [!question]- How do you give a user read-only access to one database?
> CREATE USER 'u'@'host' IDENTIFIED BY '...'; then GRANT SELECT ON dbname.* TO 'u'@'host';

> [!question]- Can privileges be granted on individual columns?
> Yes, for SELECT, INSERT, UPDATE and REFERENCES: GRANT SELECT (col1, col2) ON db.tbl TO 'u'@'host';

> [!question]- Do you need FLUSH PRIVILEGES after GRANT?
> No. GRANT, REVOKE, CREATE USER and similar statements update the in-memory grant tables immediately. FLUSH PRIVILEGES is only needed after editing the mysql.* grant tables directly.

---
[[dbms-222-privileges-and-roles|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-224-grant-all-and-with-grant-option|Next →]]

---
course: DBMS
kind: lesson
module: 20
module_name: "Views, Database-Side Logic and Safe SQL"
order: 220
title: "Parameterized queries and SQL injection"
difficulty: 
tags: [dbms, dbms-module-20]
status: todo
---
# Parameterized queries and SQL injection

<span class="badge topic">DBMS</span> <span class="badge topic">Module 20: Views, Database-Side Logic and Safe SQL</span>

> [!abstract] Concept
> **SQL injection** happens when user input is **concatenated into a SQL string**, so specially crafted input changes the query's structure. The fix is **parameterized queries (prepared statements)**: the SQL text and the data are sent **separately**, so input is always treated as a value, never as code.

## Key Points

- Classic payload: `' OR '1'='1` turns `WHERE name = '...'` into a condition that's always true.
- Consequences: data theft, auth bypass, data deletion, sometimes server compromise.
- **Prepared statements** (`?` / `%s` placeholders) are the primary defence; escaping by hand is error-prone.
- Identifiers (table/column names, ORDER BY direction) can't be parameters: **whitelist** them.
- Defence in depth: least-privilege DB users, input validation, ORMs (which parameterize), error messages that don't leak SQL.
- Stored procedures are only safe if they don't build dynamic SQL from inputs.

## Example

```python
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE users (name TEXT, secret TEXT)")
db.executemany("INSERT INTO users VALUES (?, ?)", [("alice", "a1"), ("bob", "b2")])

user_input = "nobody' OR '1'='1"

# VULNERABLE: input becomes part of the SQL text
rows = db.execute(f"SELECT name, secret FROM users WHERE name = '{user_input}'").fetchall()
print(rows)   # [('alice', 'a1'), ('bob', 'b2')]  -> every user leaked

# SAFE: input is sent as a parameter, never parsed as SQL
rows = db.execute("SELECT name, secret FROM users WHERE name = ?", (user_input,)).fetchall()
print(rows)   # []  -> no user literally named "nobody' OR '1'='1"
```

```mermaid
flowchart LR
    A[User input] --> B{How is it used?}
    B -->|string concatenation| C["SQL text changes: injection possible"]
    B -->|bound parameter| D["SQL text fixed: input is only data"]
```

## Interview Questions

> [!question]- What is SQL injection?
> An attack where untrusted input is inserted into a SQL string so that it alters the query's logic, e.g. bypassing a login check or dumping tables.

> [!question]- Why do prepared statements prevent SQL injection?
> The query structure is parsed separately from the parameter values; values are bound later and never interpreted as SQL syntax, so input can't change the query.

> [!question]- How do you safely use a user-chosen column name in ORDER BY?
> Placeholders can't stand in for identifiers, so map the user's choice against a whitelist of allowed column names and directions in application code, and reject anything else.

---
[[dbms-219-triggers-functions-and-procedures|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-221-permissions-and-transactions-part-1|Next →]]

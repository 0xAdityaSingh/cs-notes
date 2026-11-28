---
course: DBMS
kind: lesson
module: 1
module_name: "Getting Started"
order: 5
title: "Installation and Tools"
difficulty: Basic
tags: [dbms, dbms-module-1]
status: todo
---
# Installation and Tools

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 1: Getting Started</span>

> [!abstract] Concept
> To follow the course you need a **MySQL 8 server** and a **client** to send SQL to it. You can install MySQL locally, run it in Docker, or use an online playground. Clients include the `mysql` command-line tool, **MySQL Workbench**, **DBeaver** or VS Code extensions.

## Key Points

- **Local install:** official MySQL Installer (Windows), `brew install mysql` (macOS), `apt install mysql-server` (Ubuntu).
- **Docker:** `docker run -e MYSQL_ROOT_PASSWORD=secret -p 3306:3306 mysql:8` gives a disposable server.
- **CLI client:** `mysql -u root -p` then run SQL at the `mysql>` prompt.
- **GUI clients:** MySQL Workbench (official), DBeaver, TablePlus, DataGrip.
- Default port **3306**; the root user should only be used for administration.
- Online options (DB Fiddle, SQLFiddle) are fine for quick practice.

## Example

```bash
# macOS with Homebrew
brew install mysql
brew services start mysql
mysql -u root

# or Docker
docker run --name mysql8 -e MYSQL_ROOT_PASSWORD=secret -p 3306:3306 -d mysql:8
mysql -h 127.0.0.1 -P 3306 -u root -p
```

```sql
SELECT VERSION();          -- check the server version
CREATE DATABASE practice;
USE practice;
```

## Interview Questions

> [!question]- What is the difference between the MySQL server and a MySQL client?
> The server (mysqld) stores data and executes SQL; a client (mysql CLI, Workbench, an application driver) connects to it over the network and sends SQL.

> [!question]- What is MySQL's default port?
> 3306.

> [!question]- Why avoid using the root account for applications?
> Root has every privilege. If the application is compromised, the attacker controls the whole server. Apps should use a dedicated user with only the privileges they need.

---
[[dbms-004-database-systems|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-006-database-table-basics|Next →]]

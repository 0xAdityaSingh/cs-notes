---
course: DBMS
kind: lesson
module: 19
module_name: "Query Performance"
order: 214
title: "Raw Data Setup and Stored Procedures"
difficulty: Core
tags: [dbms, dbms-module-19]
status: todo
---
# Raw Data Setup and Stored Procedures

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 19: Query Performance</span>

> [!abstract] Concept
> To debug performance you need **enough data** to make problems visible. A **stored procedure** is a named block of SQL stored in the database that can take parameters, loop and branch. It's a convenient way to **generate test data** in bulk, and also to package multi-step logic close to the data.

## Key Points

- Create with `CREATE PROCEDURE name(IN p INT, OUT q INT) BEGIN ... END`; call with `CALL name(...)`.
- In the `mysql` client, change the statement delimiter (`DELIMITER $$`) so the `;` inside the body doesn't end the definition.
- Procedures support variables (`DECLARE`), loops (`WHILE`, `REPEAT`, `LOOP`), `IF`, cursors and error handlers.
- Bulk inserts are much faster **inside one transaction** or as **multi-row INSERTs** than as thousands of autocommitted single inserts.
- A recursive CTE (`WITH RECURSIVE`) can also generate number series without a procedure.
- Keep business logic in procedures sparingly: harder to version, test and scale than application code.

## Example

Generate one million orders for testing:

```sql
CREATE TABLE orders (
  id          INT PRIMARY KEY AUTO_INCREMENT,
  customer_id INT NOT NULL,
  amount      DECIMAL(10,2) NOT NULL,
  created_at  DATETIME NOT NULL
);

DELIMITER $$
CREATE PROCEDURE seed_orders(IN n INT)
BEGIN
  DECLARE i INT DEFAULT 0;
  START TRANSACTION;
  WHILE i < n DO
    INSERT INTO orders (customer_id, amount, created_at)
    VALUES (FLOOR(1 + RAND() * 50000),
            ROUND(RAND() * 1000, 2),
            NOW() - INTERVAL FLOOR(RAND() * 365) DAY);
    SET i = i + 1;
  END WHILE;
  COMMIT;
END $$
DELIMITER ;

CALL seed_orders(1000000);
```

## Interview Questions

> [!question]- What is a stored procedure?
> A named, precompiled set of SQL statements stored in the database, which can accept parameters, use variables, loops and conditions, and is executed with CALL.

> [!question]- Why wrap a bulk-insert loop in a single transaction?
> With autocommit, every INSERT is its own transaction and forces a log flush to disk. One transaction flushes once at COMMIT, which is orders of magnitude faster.

> [!question]- Why do you need DELIMITER when creating a procedure in the mysql client?
> The procedure body contains semicolons. Changing the delimiter (e.g. to $$) stops the client from sending the CREATE statement to the server at the first internal semicolon.

---
[[dbms-213-performance-debugging|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-215-debugging-queries-with-explain|Next →]]

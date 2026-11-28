---
course: DBMS
kind: lesson
module: 20
module_name: "Views, Database-Side Logic and Safe SQL"
order: 219
title: "Triggers, functions and procedures"
difficulty: 
tags: [dbms, dbms-module-20]
status: todo
---
# Triggers, functions and procedures

<span class="badge topic">DBMS</span> <span class="badge topic">Module 20: Views, Database-Side Logic and Safe SQL</span>

> [!abstract] Concept
> Databases can run code themselves. **Stored procedures** perform actions and are invoked with `CALL`. **Stored functions** return a single value and can be used inside SQL expressions. **Triggers** run automatically **before or after** an `INSERT`, `UPDATE` or `DELETE` on a table. They keep logic next to the data, but at the cost of hidden behaviour.

## Key Points

- **Procedure:** `CREATE PROCEDURE`, IN/OUT/INOUT parameters, can run any statement including transactions; called with `CALL`.
- **Function:** `CREATE FUNCTION ... RETURNS type`, must return a value, usable in SELECT/WHERE; declare `DETERMINISTIC` / `READS SQL DATA` as appropriate.
- **Trigger:** `CREATE TRIGGER t BEFORE|AFTER INSERT|UPDATE|DELETE ON tbl FOR EACH ROW`; access `NEW.col` and `OLD.col`.
- BEFORE triggers can validate or modify `NEW` values; AFTER triggers suit audit logs.
- Trigger work runs **inside the same transaction** as the statement that fired it.
- Downsides: logic hidden from application code, harder to test and debug, extra write cost, and surprising cascades.

## Example

```sql
-- Audit every salary change
CREATE TABLE salary_audit (
  emp_id     INT,
  old_salary DECIMAL(10,2),
  new_salary DECIMAL(10,2),
  changed_at DATETIME
);

CREATE TRIGGER trg_salary_audit
AFTER UPDATE ON employees
FOR EACH ROW
  INSERT INTO salary_audit
  VALUES (OLD.id, OLD.salary, NEW.salary, NOW());

-- Function usable inside queries
CREATE FUNCTION with_tax(amount DECIMAL(10,2))
RETURNS DECIMAL(10,2) DETERMINISTIC
  RETURN ROUND(amount * 1.18, 2);

SELECT id, with_tax(amount) FROM orders;
```

## Interview Questions

> [!question]- Difference between a stored procedure and a stored function?
> A function must return exactly one value and can be called inside SQL expressions; a procedure is invoked with CALL, can return results through OUT parameters or result sets, and can perform transactions.

> [!question]- BEFORE vs AFTER trigger?
> A BEFORE trigger runs before the row change and can validate or modify NEW values (or reject the change). An AFTER trigger runs once the change is applied and is typically used for auditing or derived tables.

> [!question]- Why do many teams avoid heavy use of triggers?
> They hide business logic inside the database, run implicitly (surprising side effects), are hard to test and version, add write overhead and can cascade into other triggers.

---
[[dbms-218-views-and-materialized-views|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-220-parameterized-queries-and-sql-injection|Next →]]

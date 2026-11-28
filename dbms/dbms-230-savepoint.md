---
course: DBMS
kind: lesson
module: 21
module_name: "Transactions and Access Control"
order: 230
title: "Savepoint"
difficulty: Core
tags: [dbms, dbms-module-21]
status: todo
---
# Savepoint

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 21: Transactions and Access Control</span>

> [!abstract] Concept
> A **savepoint** is a named marker inside a transaction. `ROLLBACK TO SAVEPOINT name` undoes only the work done **after** that marker, while keeping the earlier work and the transaction itself open. It enables partial rollback within a larger unit of work.

## Key Points

- `SAVEPOINT sp1;` creates a marker; `ROLLBACK TO SAVEPOINT sp1;` undoes later changes; `RELEASE SAVEPOINT sp1;` deletes the marker.
- After rolling back to a savepoint, the transaction is **still active**; you still need COMMIT or ROLLBACK.
- Savepoints created after the target are discarded by the rollback.
- A full `ROLLBACK` or `COMMIT` removes all savepoints.
- Common in batch jobs (skip a bad item, keep the rest) and as the mechanism behind **nested transactions** in ORMs.
- Locks acquired after the savepoint aren't necessarily released by rolling back to it in InnoDB.

## Example

```sql
START TRANSACTION;
INSERT INTO orders (id, customer_id, amount) VALUES (1, 10, 250.00);
SAVEPOINT after_order;

INSERT INTO order_items (order_id, product_id, qty) VALUES (1, 77, 2);
-- product 77 turns out to be out of stock:
ROLLBACK TO SAVEPOINT after_order;   -- item insert undone, order kept

INSERT INTO order_items (order_id, product_id, qty) VALUES (1, 78, 2);
COMMIT;                              -- order + item 78 saved
```

```mermaid
flowchart LR
    A[START] --> B[INSERT order] --> S((SAVEPOINT)) --> C[INSERT item 77]
    C -->|ROLLBACK TO SAVEPOINT| S
    S --> D[INSERT item 78] --> E[COMMIT]
```

## Interview Questions

> [!question]- What is a savepoint?
> A named point inside a transaction that you can roll back to, undoing only the changes made after it while keeping the transaction open.

> [!question]- Does ROLLBACK TO SAVEPOINT end the transaction?
> No. The transaction continues; you must still COMMIT or ROLLBACK it.

> [!question]- How do ORMs implement nested transactions in MySQL?
> MySQL has no true nested transactions, so ORMs map an inner 'transaction' to a SAVEPOINT; an inner rollback becomes ROLLBACK TO SAVEPOINT and an inner commit becomes RELEASE SAVEPOINT.

---
[[dbms-229-rollback|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-231-internal-working-of-transactions-timeout-and-deadlock|Next →]]

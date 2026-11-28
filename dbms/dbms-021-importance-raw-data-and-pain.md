---
course: DBMS
kind: lesson
module: 4
module_name: "Database Design"
order: 21
title: "Importance, Raw Data and Pain"
difficulty: Basic
tags: [dbms, dbms-module-4]
status: todo
---
# Importance, Raw Data and Pain

<span class="badge basic">Basic</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 4: Database Design</span>

> [!abstract] Concept
> Raw data is usually collected as one big **spreadsheet-style table**: every order row repeats the customer's name, address and the product details. That's easy to start with but causes **pain**: the same fact is stored many times, so updates miss copies, deleting a row loses unrelated facts, and you can't record something without inventing other data. These are the **anomalies** good design removes.

## Key Points

- **Redundancy:** the same customer address repeated on every order.
- **Update anomaly:** changing the address in one row but not others leaves contradictory data.
- **Insertion anomaly:** you can't add a new product until someone orders it.
- **Deletion anomaly:** deleting a customer's only order also deletes the customer's details.
- Wasted storage and slower scans from repeated text.
- The fix: split data into tables, one per entity, linked by keys (normalization).

## Example

A raw `orders_sheet`:

| order_id | customer | customer_city | product | price |
|---|---|---|---|---|
| 101 | Asha | Pune | Pen | 20 |
| 102 | Asha | Pune | Notebook | 60 |
| 103 | Ravi | Delhi | Pen | 20 |

- Asha moves to Mumbai → two rows must change (**update anomaly**).
- A new product "Stapler" can't be added without an order (**insertion anomaly**).
- Deleting order 103 loses the fact that Ravi lives in Delhi (**deletion anomaly**).

```mermaid
erDiagram
    CUSTOMERS ||--o{ ORDERS : places
    PRODUCTS ||--o{ ORDERS : "appears in"
```

## Interview Questions

> [!question]- What are update, insertion and deletion anomalies?
> Update: a fact stored in several rows must be changed everywhere or the data becomes inconsistent. Insertion: you can't store a fact without unrelated data. Deletion: removing a row unintentionally removes other facts.

> [!question]- What causes anomalies?
> Redundancy: storing facts about different entities together in one table, so the same fact repeats across rows.

> [!question]- How do you remove anomalies?
> Decompose the table into smaller tables, each describing one entity or relationship, linked by keys: normalization.

---
[[dbms-020-database-design-fundamentals|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-022-core-concepts-overview|Next →]]

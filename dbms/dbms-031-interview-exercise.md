---
course: DBMS
kind: lesson
module: 5
module_name: "ER Modeling and Formal Database Design"
order: 31
title: "Interview Exercise"
difficulty: 
tags: [dbms, dbms-module-5]
status: todo
---
# Interview Exercise

<span class="badge topic">DBMS</span> <span class="badge topic">Module 5: ER Modeling and Formal Database Design</span>

> [!abstract] Concept
> A typical design interview gives you a short product description and asks for a schema. Interviewers look for a structured approach: clarify requirements, identify entities and relationships, choose keys and constraints, normalize, then discuss indexes and trade-offs. Here's a worked exercise: design the database for a **food-delivery app**.

## Key Points

- Clarify scope: customers, restaurants, menu items, orders, delivery partners, payments, ratings.
- Entities and relationships first; tables second.
- State cardinalities out loud: one order belongs to one customer and one restaurant; an order has many items.
- Snapshot volatile data: store the **price at order time** in `order_items`, not just a link to the menu.
- Discuss indexes for the main queries (a customer's recent orders, a restaurant's active orders).
- Mention trade-offs: denormalized order totals, soft deletes, status history.

## Example

```mermaid
erDiagram
    CUSTOMER ||--o{ ORDER : places
    RESTAURANT ||--o{ MENU_ITEM : offers
    RESTAURANT ||--o{ ORDER : receives
    ORDER ||--|{ ORDER_ITEM : contains
    MENU_ITEM ||--o{ ORDER_ITEM : "ordered as"
    DELIVERY_PARTNER |o--o{ ORDER : delivers
    ORDER ||--o| PAYMENT : "paid by"
    CUSTOMER {
        bigint id PK
        string phone UK
        string name
    }
    RESTAURANT {
        bigint id PK
        string name
        string city
    }
    MENU_ITEM {
        bigint id PK
        bigint restaurant_id FK
        string name
        decimal price
        bool available
    }
    ORDER {
        bigint id PK
        bigint customer_id FK
        bigint restaurant_id FK
        bigint partner_id FK
        string status
        decimal total
        datetime placed_at
    }
    ORDER_ITEM {
        bigint order_id PK
        bigint menu_item_id PK
        int quantity
        decimal unit_price "price at order time"
    }
    PAYMENT {
        bigint id PK
        bigint order_id FK
        string method
        string status
    }
    DELIVERY_PARTNER {
        bigint id PK
        string name
        string vehicle_no
    }
```

```sql
-- index for "show my recent orders"
CREATE INDEX idx_orders_customer_time ON orders (customer_id, placed_at DESC);
-- index for "restaurant dashboard: active orders"
CREATE INDEX idx_orders_restaurant_status ON orders (restaurant_id, status);
```

## Interview Questions

> [!question]- Why store unit_price in order_items instead of reading it from menu_items?
> Menu prices change. The order must record what the customer actually paid at the time, so the price is snapshotted into the order line.

> [!question]- How would you track every status change of an order?
> Add an order_status_history(order_id, status, changed_at) table: append a row per change, keeping the current status on orders for fast reads.

> [!question]- What would you index first in this schema?
> Foreign keys used in joins, and composite indexes for the main access paths: (customer_id, placed_at) for order history and (restaurant_id, status) for restaurant dashboards.

---
[[dbms-030-choose-keys-from-business-rules|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-032-query-fundamentals|Next →]]

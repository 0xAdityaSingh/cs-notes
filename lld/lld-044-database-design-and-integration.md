---
course: Low-Level Design
module: 10
module_name: "Best practices in LLD"
order: 44
title: "Database Design and Integration"
difficulty: Core
tags: [lld, lld-module-10]
status: todo
---
# Database Design and Integration

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 10: Best practices in LLD</span>

> [!abstract] Concept
> Most LLD problems end with "how would you store this?". Good database design starts from the **entities and relationships** in your class diagram, normalises them to avoid inconsistent data, adds **indexes** for the queries you actually run, and hides persistence behind a **repository** interface so the domain code doesn't depend on SQL.

## Key Points

- Map classes to tables; **1:N** → foreign key on the N side; **M:N** → a join table.
- **Normalise** (to 3NF) to avoid update anomalies; **denormalise** selectively for read-heavy paths (and accept the sync cost).
- **Indexes** on foreign keys and on columns in frequent `WHERE`/`ORDER BY`; composite index column order matters (leftmost prefix).
- Use **constraints** (`PRIMARY KEY`, `UNIQUE`, `FOREIGN KEY`, `CHECK`) so the DB enforces invariants too.
- **Transactions** for multi-row changes; pick isolation level and use row locks (`SELECT ... FOR UPDATE`) or optimistic version columns to prevent lost updates.
- **Repository pattern:** an interface like `OrderRepository { save, findById }` with SQL and in-memory implementations.
- SQL vs NoSQL: relational for strong consistency and joins; key-value/document stores for scale and flexible schemas.

## Example

```mermaid
erDiagram
    USER ||--o{ BOOKING : makes
    ROOM ||--o{ BOOKING : "is booked in"
    HOTEL ||--|{ ROOM : has
    USER {
        bigint id PK
        string email UK
    }
    HOTEL {
        bigint id PK
        string city
    }
    ROOM {
        bigint id PK
        bigint hotel_id FK
        string type
    }
    BOOKING {
        bigint id PK
        bigint user_id FK
        bigint room_id FK
        date check_in
        date check_out
        int version
    }
```

```sql
CREATE INDEX idx_booking_room_dates ON booking (room_id, check_in, check_out);

-- Optimistic locking: update only if nobody changed the row since we read it
UPDATE booking SET check_out = '2026-12-05', version = version + 1
WHERE id = 42 AND version = 3;   -- 0 rows updated means someone else won; retry
```

Repository pattern in C++:

```cpp
#include <optional>
#include <string>
#include <unordered_map>

struct Booking { long long id; long long userId; long long roomId; };

struct BookingRepository {                       // domain code depends only on this
    virtual ~BookingRepository() = default;
    virtual void save(const Booking& b) = 0;
    virtual std::optional<Booking> findById(long long id) = 0;
};

class InMemoryBookingRepository : public BookingRepository {   // tests / prototypes
public:
    void save(const Booking& b) override { rows[b.id] = b; }
    std::optional<Booking> findById(long long id) override {
        auto it = rows.find(id);
        if (it == rows.end()) return std::nullopt;
        return it->second;
    }
private:
    std::unordered_map<long long, Booking> rows;
};
// A SqlBookingRepository would implement the same interface with real queries.
```

## Interview Questions

> [!question]- How do you model a many-to-many relationship?
> With a join table holding foreign keys to both sides (e.g. student_course(student_id, course_id)), usually with a composite primary key or unique constraint on the pair.

> [!question]- Optimistic vs pessimistic locking?
> Pessimistic locking takes a row lock (SELECT ... FOR UPDATE) before modifying, blocking others. Optimistic locking reads a version number and updates only if it's unchanged, retrying on conflict; it's better when conflicts are rare.

> [!question]- What is the repository pattern and why use it?
> An interface that exposes collection-like operations (save, findById, findBy...) for an aggregate and hides the persistence technology. Domain logic stays independent of SQL, and tests can use an in-memory implementation.

---
[[lld-043-all-about-apis|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-045-how-to-approach-a-lld-interview|Next →]]

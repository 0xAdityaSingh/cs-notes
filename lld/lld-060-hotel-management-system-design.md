---
course: Low-Level Design
module: 12
module_name: "Interview Problems (Part-2)"
order: 60
title: "Hotel Management System Design"
difficulty: Core
tags: [lld, lld-module-12]
status: todo
---
# Hotel Management System Design

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 12: Interview Problems (Part-2)</span>

> [!abstract] Concept
> Design a **hotel management system** where guests can search for available rooms by type and dates, book a room, cancel a booking, check in, check out and pay. Staff manage rooms and see occupancy. The core challenge is **never double-booking a room** for overlapping dates.

## Key Points

- **Functional:** add rooms (single, double, suite), search availability by type and date range, book, cancel, check in, check out, generate an invoice and take payment (card, cash, UPI).
- **Non-functional:** no double booking under concurrent requests, consistent pricing, fast availability search, audit trail of booking changes.
- **Core entities:** `Hotel`, `Room` (number, type, price per night), `Guest`, `Booking` (room, guest, check-in day, check-out day, status), `Payment`, `BookingService`.
- **Overlap rule:** two stays `[a1, b1)` and `[a2, b2)` clash exactly when `a1 < b2 && a2 < b1` (check-out day is free for the next guest).
- **Strategy:** payment methods and pricing (weekend, seasonal) are swappable strategies.
- **Observer:** guests or staff get notified on booking confirmation and cancellation.
- **Booking status:** Reserved → CheckedIn → CheckedOut, or Reserved → Cancelled.

## Example

```mermaid
classDiagram
    class Hotel {
        -string name
        -List~Room~ rooms
        +addRoom(room)
    }
    class Room {
        -int number
        -RoomType type
        -int pricePerNight
    }
    class RoomType {
        <<enumeration>>
        SINGLE
        DOUBLE
        SUITE
    }
    class Guest {
        -string id
        -string name
    }
    class Booking {
        -int id
        -Room* room
        -Guest* guest
        -int checkIn
        -int checkOut
        -BookingStatus status
        +overlaps(in, out) bool
        +nights() int
    }
    class BookingStatus {
        <<enumeration>>
        RESERVED
        CHECKED_IN
        CHECKED_OUT
        CANCELLED
    }
    class BookingService {
        +search(type, in, out) List~Room~
        +book(guest, room, in, out) Booking
        +cancel(bookingId)
        +checkIn(bookingId)
        +checkOut(bookingId, PaymentStrategy) int
    }
    class PaymentStrategy {
        <<interface>>
        +pay(amount) bool
    }
    class CardPayment
    class CashPayment
    PaymentStrategy <|.. CardPayment
    PaymentStrategy <|.. CashPayment
    Hotel "1" *-- "many" Room
    Room --> RoomType
    Booking --> Room
    Booking --> Guest
    Booking --> BookingStatus
    BookingService --> Hotel
    BookingService --> Booking
    BookingService ..> PaymentStrategy
```

**Booking lifecycle:**

```mermaid
stateDiagram-v2
    [*] --> Reserved: book
    Reserved --> Cancelled: cancel
    Reserved --> CheckedIn: check in
    CheckedIn --> CheckedOut: check out + pay
    Cancelled --> [*]
    CheckedOut --> [*]
```

**Booking flow:**

```mermaid
sequenceDiagram
    participant G as Guest
    participant S as BookingService
    participant R as Room bookings
    G->>S: search(DOUBLE, day 5, day 8)
    S->>R: any active booking overlapping [5, 8)?
    R-->>S: room 201 free
    S-->>G: [room 201]
    G->>S: book(room 201, 5, 8)
    S->>R: re-check overlap and insert (under lock)
    S-->>G: booking #1 RESERVED
```

**Patterns used:** [[lld-025-strategy-pattern|Strategy]] for payment and pricing, [[lld-024-observer-pattern|Observer]] for notifications, and [[lld-012-factory-method|Factory Method]] for creating room types. The code is on [[lld-061-hotel-management-system-code|Hotel Management System Code]].

## Interview Questions

> [!question]- How do you prevent double booking when two guests book the same room at the same time?
> Check for overlap and insert the booking atomically: a lock per room (or a database transaction with a unique/exclusion constraint or `SELECT ... FOR UPDATE` on the room). Searching can be optimistic, but booking must re-check under the lock.

> [!question]- How do you check whether two date ranges overlap?
> With half-open ranges [in, out), two bookings overlap exactly when `in1 < out2 && in2 < out1`. This lets one guest check out on the same day another checks in.

> [!question]- How would you make availability search fast for a large hotel chain?
> Index bookings by room and date (or keep a per-room interval tree / sorted list), cache per-day availability counts per room type, and only do the exact overlap check on candidate rooms.

---
[[lld-059-atm-machine-code|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-061-hotel-management-system-code|Next →]]

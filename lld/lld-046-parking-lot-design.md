---
course: Low-Level Design
module: 11
module_name: "Interview Problems (Part-1)"
order: 46
title: "Parking Lot (Design)"
difficulty: Core
tags: [lld, lld-module-11]
status: todo
---
# Parking Lot (Design)

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 11: Interview Problems (Part-1)</span>

> [!abstract] Concept
> Design a **parking lot** with several floors. Each floor has spots of different sizes (**small, compact, large**) for different vehicles (**motorcycle, car, truck**). Drivers enter through a gate, get a **ticket** for an assigned spot, and pay at exit based on **how long they stayed**. Display boards show how many spots are free, and several gates operate at the same time.

## Key Points

- **Functional:** park a vehicle in the smallest spot that fits, issue a ticket, free the spot on exit, compute the fee, show free-spot counts per floor/type.
- **Non-functional:** multiple entry/exit gates work **concurrently** without double-booking a spot; pricing and spot-selection rules are easy to change; O(spots) or better lookup.
- **Core entities:** `ParkingLot`, `ParkingFloor`, `ParkingSpot`, `Vehicle` (+ subtypes), `Ticket`, `EntryGate` / `ExitGate`, `PricingStrategy`, `SpotAllocationStrategy`, `DisplayBoard`.
- **Fit rules:** motorcycle → small/compact/large; car → compact/large; truck → large. Prefer the smallest fitting spot so big spots stay free for big vehicles.
- **Fee:** every started hour is charged at a rate that depends on the vehicle type (e.g. 150 minutes = 3 hours).
- Ask clarifying questions first: number of floors, spot types, payment methods, reservations, EV charging, lost tickets.

## Example

**Class diagram**

```mermaid
classDiagram
    class ParkingLot {
        <<singleton>>
        -List~ParkingFloor~ floors
        -Map~int, Ticket~ activeTickets
        -SpotAllocationStrategy allocation
        -PricingStrategy pricing
        +getInstance() ParkingLot
        +park(Vehicle v) Ticket
        +unpark(int ticketId) double
        +subscribe(ParkingObserver o)
    }
    class ParkingFloor {
        -int number
        -List~ParkingSpot~ spots
        +freeSpots(SpotType t) int
    }
    class ParkingSpot {
        -int id
        -SpotType type
        -Vehicle vehicle
        +isFree() bool
        +assign(Vehicle v)
        +release()
    }
    class Vehicle {
        <<abstract>>
        -String plate
        +getType() VehicleType
    }
    class Motorcycle
    class Car
    class Truck
    class Ticket {
        -int id
        -Vehicle vehicle
        -ParkingSpot spot
        -DateTime entryTime
    }
    class SpotAllocationStrategy {
        <<interface>>
        +find(List~ParkingSpot~ spots, VehicleType t) ParkingSpot
    }
    class NearestFirstStrategy
    class PricingStrategy {
        <<interface>>
        +fee(Ticket t, DateTime exit) double
    }
    class HourlyPricing
    class ParkingObserver {
        <<interface>>
        +onAvailabilityChanged(int free)
    }
    class DisplayBoard
    class EntryGate {
        +admit(Vehicle v) Ticket
    }
    class ExitGate {
        +release(Ticket t) double
    }

    ParkingLot "1" *-- "many" ParkingFloor
    ParkingFloor "1" *-- "many" ParkingSpot
    Vehicle <|-- Motorcycle
    Vehicle <|-- Car
    Vehicle <|-- Truck
    ParkingSpot --> Vehicle : holds
    Ticket --> Vehicle
    Ticket --> ParkingSpot
    SpotAllocationStrategy <|.. NearestFirstStrategy
    PricingStrategy <|.. HourlyPricing
    ParkingObserver <|.. DisplayBoard
    ParkingLot --> SpotAllocationStrategy
    ParkingLot --> PricingStrategy
    ParkingLot --> ParkingObserver : notifies
    EntryGate --> ParkingLot
    ExitGate --> ParkingLot
```

**Main flow: park, then exit and pay**

```mermaid
sequenceDiagram
    actor Driver
    participant Entry as EntryGate
    participant Lot as ParkingLot
    participant Alloc as SpotAllocationStrategy
    participant Spot as ParkingSpot
    participant Exit as ExitGate
    participant Price as PricingStrategy
    Driver->>Entry: arrive with vehicle
    Entry->>Lot: park(vehicle)
    Lot->>Alloc: find(spots, vehicle type)
    Alloc-->>Lot: smallest free fitting spot
    Lot->>Spot: assign(vehicle)
    Lot-->>Entry: Ticket
    Entry-->>Driver: ticket
    Driver->>Exit: hand over ticket
    Exit->>Lot: unpark(ticketId)
    Lot->>Price: fee(ticket, exit time)
    Price-->>Lot: amount
    Lot->>Spot: release()
    Lot-->>Exit: amount
    Exit-->>Driver: pay amount, gate opens
```

**Design patterns used**
- [[lld-011-singleton-design-pattern|Singleton]]: one `ParkingLot` instance shared by every gate.
- [[lld-025-strategy-pattern|Strategy]]: `PricingStrategy` (hourly, flat, weekend) and `SpotAllocationStrategy` (nearest first, per-floor balancing) can be swapped without touching `ParkingLot`.
- [[lld-012-factory-method|Factory Method]]: create the right `Vehicle` / `ParkingSpot` subtype from input.
- [[lld-024-observer-pattern|Observer]]: display boards subscribe to availability changes instead of polling.

## Interview Questions

> [!question]- How do you stop two gates from assigning the same spot?
> Make finding and assigning a spot one atomic step: hold a lock (per lot, or per floor / spot type for more throughput) around find + assign, or use compare-and-swap on the spot's state. Checking `isFree()` and assigning in separate steps is a race.

> [!question]- Why use a Strategy for pricing instead of an if-else in ParkingLot?
> Pricing rules change often (weekends, events, monthly passes). A strategy interface keeps those rules in their own classes, so adding one doesn't modify ParkingLot (Open/Closed Principle) and each rule can be tested alone.

> [!question]- How would you support EV charging spots?
> Add an `ElectricSpot` type (or a charging capability on spots), extend the fit rules so EVs prefer charging spots, and add a pricing strategy that charges for energy used on top of parking time.

---
[[lld-045-how-to-approach-a-lld-interview|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-047-parking-lot-code|Next →]]

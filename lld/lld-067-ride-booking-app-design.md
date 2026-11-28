---
course: Low-Level Design
module: 13
module_name: "Interview Problems (Part-3)"
order: 67
title: "Ride Booking App Design"
difficulty: Core
tags: [lld, lld-module-13]
status: todo
---
# Ride Booking App Design

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 13: Interview Problems (Part-3)</span>

> [!abstract] Concept
> Design a **ride booking app** (like Uber or Ola): a rider requests a ride from a pickup to a drop location, the system **matches** a nearby available driver, the driver accepts, the trip goes through its lifecycle (driver arriving → in progress → completed), the **fare** is calculated, and the rider **pays**. Both sides can rate each other.

## Key Points

- **Functional:** rider requests ride, fare estimate, match driver, driver accepts/rejects, live trip states, fare calculation, payment, ratings, cancellation.
- **Core entities:** `Rider`, `Driver` (location, status AVAILABLE / ON_TRIP / OFFLINE), `Vehicle` (type: bike, auto, sedan, SUV), `Location`, `Ride` (status, fare), `Payment`.
- **Ride state machine:** REQUESTED → ACCEPTED → DRIVER_ARRIVED → IN_PROGRESS → COMPLETED, with CANCELLED from the early states; use the [[lld-028-state-pattern|State]] pattern or an enum with guarded transitions.
- **Matching** is a [[lld-025-strategy-pattern|Strategy]]: nearest driver, highest rated, or least idle time, swappable without touching `RideService`.
- **Fare** is also a Strategy: base + per-km + per-minute, times a surge multiplier, depending on vehicle type.
- **Concurrency:** a driver must not be assigned to two rides; claim the driver atomically (lock or compare-and-set on status).
- **Notifications** via [[lld-024-observer-pattern|Observer]]; vehicle creation via [[lld-012-factory-method|Factory]].

## Example

```mermaid
classDiagram
    class Rider {
        +string id
        +string name
        +double rating
    }
    class Driver {
        +string id
        +Location location
        +DriverStatus status
        +Vehicle vehicle
    }
    class Vehicle {
        +string plate
        +VehicleType type
    }
    class Location {
        +double lat
        +double lng
        +distanceTo(other) double
    }
    class Ride {
        +string id
        +Rider rider
        +Driver driver
        +Location pickup
        +Location drop
        +RideStatus status
        +long fare
    }
    class MatchingStrategy {
        <<interface>>
        +match(ride, drivers) Driver
    }
    class NearestDriverStrategy
    class FareStrategy {
        <<interface>>
        +calculate(ride) long
    }
    class RideService {
        +requestRide(rider, pickup, drop, type) Ride
        +startRide(rideId)
        +completeRide(rideId)
    }
    Driver --> Vehicle
    Driver --> Location
    Ride --> Rider
    Ride --> Driver
    MatchingStrategy <|.. NearestDriverStrategy
    RideService --> MatchingStrategy
    RideService --> FareStrategy
    RideService --> Ride
```

```mermaid
sequenceDiagram
    participant R as Rider
    participant S as RideService
    participant M as MatchingStrategy
    participant D as Driver
    participant P as PaymentService
    R->>S: requestRide(pickup, drop, SEDAN)
    S->>M: match(ride, available drivers)
    M-->>S: nearest driver
    S->>D: offer ride
    D-->>S: accept
    S-->>R: driver assigned, status ACCEPTED
    D->>S: arrived, start trip
    S-->>R: status IN_PROGRESS
    D->>S: end trip
    S->>S: fare = FareStrategy.calculate(ride)
    S->>P: charge rider
    P-->>S: paid
    S-->>R: status COMPLETED, receipt
```

Full implementation: [[lld-068-ride-booking-app-code|Ride Booking App Code]].

## Interview Questions

> [!question]- How do you stop two riders from being matched to the same driver?
> Claim the driver atomically: under a lock (or with a compare-and-set on the driver's status from AVAILABLE to ON_TRIP) check the driver is still available before assigning. If the claim fails, try the next candidate. In a database this is a conditional update `WHERE status = 'AVAILABLE'`.

> [!question]- How would you find nearby drivers efficiently at scale?
> Index driver locations spatially, e.g. geohash or a quadtree / S2 cells (or Redis GEO). Look up the rider's cell and its neighbours, then rank only those drivers by distance instead of scanning all drivers.

> [!question]- Which design patterns fit a ride booking system?
> Strategy for matching and fare calculation, State for the ride lifecycle, Observer for notifying riders and drivers, Factory for creating vehicles or rides by type, and Singleton or dependency injection for the services.

---
[[lld-066-digital-wallet-code|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-068-ride-booking-app-code|Next →]]

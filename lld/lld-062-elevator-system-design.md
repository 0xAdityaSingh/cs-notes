---
course: Low-Level Design
module: 13
module_name: "Interview Problems (Part-3)"
order: 62
title: "Elevator System Design"
difficulty: Core
tags: [lld, lld-module-13]
status: todo
---
# Elevator System Design

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 13: Interview Problems (Part-3)</span>

> [!abstract] Concept
> Design an **elevator system** for a building with several floors and several elevator cars. People press **hall buttons** (up/down) on a floor and **car buttons** (destination floor) inside a car. The system must decide **which car serves each hall call** and **in what order each car visits floors**, moving efficiently and never skipping a requested stop.

## Key Points

- **Functional:** handle hall calls (floor + direction) and car calls (destination), move cars floor by floor, open/close doors at stops, show each car's floor and direction, emergency stop and maintenance mode.
- **Non-functional:** low average wait and travel time, no starvation of any floor, safety (doors never open while moving, capacity limit), fault tolerance (a broken car is excluded from dispatch).
- **Core entities:** `ElevatorSystem` (controller), `ElevatorCar` (current floor, direction, state, stop list), `Request` (floor, direction or destination), `Dispatcher` (picks a car), `SchedulingStrategy`, `Door`, `Display`.
- **Car scheduling:** LOOK (elevator algorithm): keep moving in the current direction while there are stops ahead, then reverse.
- **Dispatching:** pick the car that can reach the call soonest, preferring cars already moving toward the floor in the same direction.
- **State:** each car is `IDLE`, `MOVING_UP`, `MOVING_DOWN`, `DOORS_OPEN` or `MAINTENANCE`.

## Example

```mermaid
classDiagram
    class ElevatorSystem {
        -List~ElevatorCar~ cars
        -DispatchStrategy* dispatcher
        +hallCall(floor, direction)
        +carCall(carId, floor)
        +step()
    }
    class ElevatorCar {
        -int id
        -int floor
        -Direction direction
        -CarState state
        -Set~int~ stops
        +addStop(floor)
        +step()
    }
    class Direction {
        <<enumeration>>
        UP
        DOWN
        IDLE
    }
    class CarState {
        <<enumeration>>
        IDLE
        MOVING
        DOORS_OPEN
        MAINTENANCE
    }
    class DispatchStrategy {
        <<interface>>
        +choose(cars, floor, direction) ElevatorCar
    }
    class NearestCarStrategy
    class RoundRobinStrategy
    DispatchStrategy <|.. NearestCarStrategy
    DispatchStrategy <|.. RoundRobinStrategy
    class Display {
        +update(car)
    }
    ElevatorSystem "1" *-- "many" ElevatorCar
    ElevatorSystem --> DispatchStrategy
    ElevatorCar --> Direction
    ElevatorCar --> CarState
    ElevatorCar ..> Display : notifies
```

**Car states:**

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Moving: stop requested
    Moving --> DoorsOpen: reached a stop
    DoorsOpen --> Moving: more stops
    DoorsOpen --> Idle: no stops left
    Idle --> Maintenance: fault / maintenance
    Moving --> Maintenance: emergency stop
    Maintenance --> Idle: repaired
```

**Hall call flow:**

```mermaid
sequenceDiagram
    participant P as Person on floor 7
    participant S as ElevatorSystem
    participant D as DispatchStrategy
    participant C as Car 2
    P->>S: hallCall(7, DOWN)
    S->>D: choose(cars, 7, DOWN)
    D-->>S: car 2 (closest, heading down)
    S->>C: addStop(7)
    C->>C: LOOK: keep direction, stop at 7
    C-->>P: doors open at floor 7
```

**Patterns used:** [[lld-025-strategy-pattern|Strategy]] for dispatching and car scheduling, [[lld-028-state-pattern|State]] for each car's mode, [[lld-024-observer-pattern|Observer]] for floor displays, and [[lld-026-command-pattern|Command]] if requests are queued as objects. The code is on [[lld-063-elevator-system-code|Elevator System Code]].

## Interview Questions

> [!question]- Why use the LOOK (elevator) algorithm instead of serving requests in arrival order?
> Serving in arrival order makes the car zigzag across the building. LOOK sweeps in one direction serving every stop on the way, then reverses, which cuts travel distance and bounds how long any floor waits.

> [!question]- How do you choose which elevator serves a hall call?
> Estimate each car's cost to reach the floor: distance if it's idle or already moving toward the floor in the same direction, otherwise the distance to finish its current sweep and come back. Pick the lowest cost; put the rule behind a strategy so it can change.

> [!question]- How would you handle peak hours (everyone going up from the lobby in the morning)?
> Swap in a different dispatch strategy: park idle cars at the lobby, group passengers by destination floor (destination dispatch), or reserve some cars as express to upper floors.

---
[[lld-061-hotel-management-system-code|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-063-elevator-system-code|Next →]]

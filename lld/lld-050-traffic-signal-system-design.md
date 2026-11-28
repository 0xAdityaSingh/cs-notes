---
course: Low-Level Design
module: 11
module_name: "Interview Problems (Part-1)"
order: 50
title: "Traffic Signal System (Design)"
difficulty: Core
tags: [lld, lld-module-11]
status: todo
---
# Traffic Signal System (Design)

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 11: Interview Problems (Part-1)</span>

> [!abstract] Concept
> Design a **traffic signal controller** for a four-way intersection. Each road (north, south, east, west) has a light that cycles **green → yellow → red**. Directions that conflict (north-south vs east-west) must **never be green at the same time**. Green times can be fixed or adapt to traffic, and an **emergency vehicle** can request priority for its direction.

## Key Points

- **Functional:** cycle phases (NS green while EW red, then EW green), configurable green/yellow durations, adaptive timing from sensor counts, emergency override, manual override by an operator.
- **Non-functional:** **safety first**: no conflicting greens ever, yellow always comes before red; deterministic timing; fail-safe (flashing red) on errors.
- **Core entities:** `TrafficController`, `Intersection`, `Phase` (lights that go green together), `TrafficLight`, `LightState` (`GreenState`, `YellowState`, `RedState`), `TimingStrategy` (fixed / adaptive), `EmergencyRequest`.
- A **phase** groups non-conflicting lights; the controller moves through phases in order.
- Changing phase always goes current green → yellow → red, then the next phase turns green.
- Ask: pedestrian crossings? left-turn arrows? how many roads? coordination with neighbouring intersections?

## Example

**Light states**

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Red
    Red --> Green: phase starts
    Green --> Yellow: green time over or emergency elsewhere
    Yellow --> Red: yellow time over
```

**Class diagram**

```mermaid
classDiagram
    class TrafficController {
        -List~Phase~ phases
        -int current
        -int timeLeft
        -TimingStrategy timing
        -int pendingEmergency
        +start()
        +tick(int seconds)
        +requestEmergency(int phase)
    }
    class Phase {
        -String name
        -List~TrafficLight~ lights
        -int greenSeconds
        -int yellowSeconds
    }
    class TrafficLight {
        -String road
        -LightState state
        +next()
        +color() Color
    }
    class LightState {
        <<interface>>
        +color() Color
        +next() LightState
    }
    class GreenState
    class YellowState
    class RedState
    class TimingStrategy {
        <<interface>>
        +greenTime(Phase p, int waitingCars) int
    }
    class FixedTiming
    class AdaptiveTiming
    class SignalObserver {
        <<interface>>
        +onChange(String road, Color c)
    }

    TrafficController "1" *-- "many" Phase
    Phase "1" o-- "many" TrafficLight
    TrafficLight --> LightState
    LightState <|.. GreenState
    LightState <|.. YellowState
    LightState <|.. RedState
    TrafficController --> TimingStrategy
    TimingStrategy <|.. FixedTiming
    TimingStrategy <|.. AdaptiveTiming
    TrafficController --> SignalObserver : notifies
```

**Main flow: normal cycle and an emergency**

```mermaid
sequenceDiagram
    participant C as TrafficController
    participant NS as North-South lights
    participant EW as East-West lights
    participant T as TimingStrategy
    C->>T: greenTime(NS)
    C->>NS: Red to Green
    Note over C: green time runs out
    C->>NS: Green to Yellow
    C->>NS: Yellow to Red
    C->>T: greenTime(EW)
    C->>EW: Red to Green
    Note over C: ambulance requests NS
    C->>EW: Green to Yellow immediately
    C->>EW: Yellow to Red
    C->>NS: Red to Green
```

**Design patterns used**
- [[lld-028-state-pattern|State]]: each light's behaviour (what comes next) lives in `GreenState`, `YellowState`, `RedState` instead of a switch.
- [[lld-025-strategy-pattern|Strategy]]: `TimingStrategy` swaps fixed timing for sensor-based adaptive timing.
- [[lld-024-observer-pattern|Observer]]: pedestrian signals, displays and monitoring subscribe to light changes.
- [[lld-011-singleton-design-pattern|Singleton]]: one controller per intersection (if the system manages a single intersection).

## Interview Questions

> [!question]- How do you guarantee two conflicting directions are never green together?
> Only the controller changes lights, and it always takes the current phase through yellow to red before turning the next phase green. A safety check after every tick asserts that at most one phase has a non-red light; on violation, switch everything to flashing red.

> [!question]- Why use the State pattern for the lights?
> Each colour knows its successor (green → yellow → red → green), so transitions can't skip yellow by accident, and adding a state such as flashing red or a left-turn arrow means adding a class instead of editing switch statements everywhere.

> [!question]- How would emergency vehicle priority work?
> The emergency request records the requested phase. If that phase is already green, extend it; otherwise cut the current green short (go to yellow now), and after red make the requested phase the next green instead of the normal order.

---
[[lld-049-logging-framework-code|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-051-traffic-signal-system-code|Next →]]

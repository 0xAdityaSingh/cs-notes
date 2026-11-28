---
course: Low-Level Design
module: 13
module_name: "Interview Problems (Part-3)"
order: 63
title: "Elevator System Code"
difficulty: Pro
tags: [lld, lld-module-13]
status: todo
---
# Elevator System Code

<span class="badge pro">Pro</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 13: Interview Problems (Part-3)</span>

> [!abstract] Concept
> The code simulates the design in discrete **ticks**: each tick, every car moves one floor toward its next stop (LOOK order) or opens its doors if it arrived. Hall calls go through a **dispatch strategy** (nearest suitable car) and become stops on the chosen car; car calls go straight to that car. Everything is deterministic, so the demo output is the same on every run.

## Key Points

- Each car keeps its stops in a `set<int>`; LOOK picks the nearest stop **in the current direction**, and reverses only when none are left ahead.
- A car that arrives at a stop spends one tick with doors open, then continues.
- `NearestCarStrategy` cost: distance if the car is idle or moving toward the floor, otherwise distance to the far end of its sweep and back.
- The dispatcher is an interface, so the system can switch strategy at runtime.
- The simulation runs until all cars are idle, with a safety cap on ticks.
- Cars in maintenance are skipped by the dispatcher.

## Example

```cpp
#include <cstdlib>
#include <iostream>
#include <memory>
#include <set>
#include <string>
#include <vector>
using namespace std;

enum class Dir { UP, DOWN, IDLE };
string dirName(Dir d) { return d == Dir::UP ? "UP" : d == Dir::DOWN ? "DOWN" : "IDLE"; }

class ElevatorCar {
public:
    int id, floor;
    Dir dir = Dir::IDLE;
    bool doorsOpen = false, maintenance = false;
    set<int> stops;
    ElevatorCar(int id, int floor) : id(id), floor(floor) {}

    void addStop(int f) { if (f != floor || dir != Dir::IDLE) stops.insert(f); }

    // one tick of the LOOK algorithm
    void step(int t) {
        if (doorsOpen) { doorsOpen = false; cout << "t=" << t << "  car " << id << " doors close at " << floor << "\n"; }
        if (stops.empty()) { dir = Dir::IDLE; return; }
        bool above = stops.upper_bound(floor) != stops.end();
        bool below = stops.lower_bound(floor) != stops.begin();
        if (dir == Dir::IDLE || (dir == Dir::UP && !above) || (dir == Dir::DOWN && !below))
            dir = above && (dir != Dir::DOWN || !below) ? Dir::UP : Dir::DOWN;   // reverse only when nothing ahead
        floor += dir == Dir::UP ? 1 : -1;
        if (stops.erase(floor)) {
            doorsOpen = true;
            cout << "t=" << t << "  car " << id << " stops at floor " << floor << " (doors open)\n";
            if (stops.empty()) dir = Dir::IDLE;
        }
    }
};

class DispatchStrategy {
public:
    virtual ~DispatchStrategy() = default;
    virtual ElevatorCar* choose(vector<unique_ptr<ElevatorCar>>& cars, int floor, Dir want) = 0;
};

class NearestCarStrategy : public DispatchStrategy {
    int topFloor;
    int cost(const ElevatorCar& c, int floor) const {
        if (c.dir == Dir::IDLE) return abs(c.floor - floor);
        bool towards = (c.dir == Dir::UP && floor >= c.floor) || (c.dir == Dir::DOWN && floor <= c.floor);
        if (towards) return abs(c.floor - floor);
        int end = c.dir == Dir::UP ? *c.stops.rbegin() : *c.stops.begin();   // finish sweep, come back
        return abs(c.floor - end) + abs(end - floor);
    }
public:
    explicit NearestCarStrategy(int top) : topFloor(top) {}
    ElevatorCar* choose(vector<unique_ptr<ElevatorCar>>& cars, int floor, Dir) override {
        ElevatorCar* best = nullptr; int bestCost = 1 << 30;
        for (auto& c : cars)
            if (!c->maintenance && cost(*c, floor) < bestCost) { bestCost = cost(*c, floor); best = c.get(); }
        return best;
    }
};

class ElevatorSystem {
    vector<unique_ptr<ElevatorCar>> cars;
    unique_ptr<DispatchStrategy> dispatcher;
public:
    int tick = 0;
    ElevatorSystem(int nCars, unique_ptr<DispatchStrategy> d) : dispatcher(std::move(d)) {
        for (int i = 1; i <= nCars; i++) cars.push_back(make_unique<ElevatorCar>(i, 0));
    }
    ElevatorCar& car(int id) { return *cars[id - 1]; }
    void hallCall(int floor, Dir want) {
        ElevatorCar* c = dispatcher->choose(cars, floor, want);
        cout << "t=" << tick << " hall call floor " << floor << " " << dirName(want) << " -> car " << c->id << "\n";
        c->addStop(floor);
    }
    void carCall(int id, int floor) {
        cout << "t=" << tick << " car " << id << " button " << floor << "\n";
        car(id).addStop(floor);
    }
    bool busy() const {
        for (auto& c : cars) if (!c->stops.empty() || c->doorsOpen) return true;
        return false;
    }
    void step() {
        tick++;
        for (auto& c : cars) c->step(tick);
    }
    void status() const {
        for (auto& c : cars) cout << "  car " << c->id << ": floor " << c->floor << ", " << dirName(c->dir) << "\n";
    }
};

int main() {
    ElevatorSystem sys(2, make_unique<NearestCarStrategy>(10));
    sys.car(2).floor = 9;            // car 2 starts high up

    sys.hallCall(3, Dir::UP);        // car 1 (from 0) is closer
    sys.hallCall(8, Dir::DOWN);      // car 2 (from 9) is closer
    for (int i = 0; i < 3; i++) sys.step();
    sys.carCall(1, 7);               // passenger in car 1 goes up to 7
    sys.carCall(2, 2);               // passenger in car 2 goes down to 2
    sys.hallCall(5, Dir::UP);        // car 1 is heading up past 5
    int cap = 50;
    while (sys.busy() && cap--) sys.step();
    cout << "all idle at t=" << sys.tick << "\n";
    sys.status();
}
```

## Interview Questions

> [!question]- How would you add an express elevator that only serves certain floors?
> Give each car a set of allowed floors and make the dispatch strategy skip cars that can't serve the requested floor. The car's `addStop` can also reject floors outside its set.

> [!question]- How would you handle capacity limits?
> Track load (weight sensor or passenger count) on each car. When full, the car keeps its car-call stops but ignores new hall calls, and the dispatcher excludes it until load drops.

> [!question]- How would you test an elevator controller?
> Make time a discrete tick (as here) so tests are deterministic, then assert on car positions and served stops after scripted request sequences; test strategies in isolation with fake car states.

---
[[lld-062-elevator-system-design|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-064-digital-wallet-design|Next →]]

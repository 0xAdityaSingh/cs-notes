---
course: Low-Level Design
module: 11
module_name: "Interview Problems (Part-1)"
order: 47
title: "Parking Lot (Code)"
difficulty: Pro
tags: [lld, lld-module-11]
status: todo
---
# Parking Lot (Code)

<span class="badge pro">Pro</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 11: Interview Problems (Part-1)</span>

> [!abstract] Concept
> This program implements the parking lot design. `ParkingLot` is a **Singleton** holding all spots, the active tickets, a **Strategy** for spot allocation and a **Strategy** for pricing. `park` and `unpark` run under **one mutex**, so concurrent gates can never hand out the same spot. Display boards are **Observers** notified on every change. Time is passed in as minutes, so the demo is deterministic.

## Key Points

- Spots are stored as `unique_ptr<ParkingSpot>`, so the `ParkingSpot*` inside tickets stays valid when more floors are added.
- `fittingSpots()` lists spot types smallest-first, so the allocation strategy gives each vehicle the tightest fit.
- Find + assign happens inside one `lock_guard`: this is what prevents double-booking between gates.
- Fee = started hours × per-type rate; a ticket can only be used once (`unpark` throws on an unknown ticket).
- Observers are notified while the lock is held: simple and consistent, but observers must be fast and must not call back into the lot.
- `main()` checks its own results (fees, free counts, the concurrent-arrival race) and returns 1 if anything is wrong.

## Example

```cpp
#include <algorithm>
#include <atomic>
#include <iostream>
#include <memory>
#include <mutex>
#include <optional>
#include <stdexcept>
#include <string>
#include <thread>
#include <unordered_map>
#include <vector>

enum class VehicleType { Motorcycle, Car, Truck };
enum class SpotType { Small, Compact, Large };

const char* spotName(SpotType t) {
    switch (t) {
        case SpotType::Small:   return "small";
        case SpotType::Compact: return "compact";
        case SpotType::Large:   return "large";
    }
    return "?";
}

struct Vehicle {
    std::string plate;
    VehicleType type;
};

// Spot types a vehicle can use, tightest fit first.
std::vector<SpotType> fittingSpots(VehicleType t) {
    switch (t) {
        case VehicleType::Motorcycle: return {SpotType::Small, SpotType::Compact, SpotType::Large};
        case VehicleType::Car:        return {SpotType::Compact, SpotType::Large};
        case VehicleType::Truck:      return {SpotType::Large};
    }
    return {};
}

class ParkingSpot {
public:
    ParkingSpot(int floor, int id, SpotType type) : floor_(floor), id_(id), type_(type) {}
    bool isFree() const { return !vehicle_.has_value(); }
    void assign(const Vehicle& v) { vehicle_ = v; }
    void release() { vehicle_.reset(); }
    int floor() const { return floor_; }
    int id() const { return id_; }
    SpotType type() const { return type_; }
private:
    int floor_, id_;
    SpotType type_;
    std::optional<Vehicle> vehicle_;
};

struct Ticket {
    int id;
    Vehicle vehicle;
    ParkingSpot* spot;
    long entryMinute;
};

// Strategy: which spot to give a vehicle.
class SpotAllocationStrategy {
public:
    virtual ~SpotAllocationStrategy() = default;
    virtual ParkingSpot* find(const std::vector<std::unique_ptr<ParkingSpot>>& spots, VehicleType type) = 0;
};

class NearestFirstStrategy : public SpotAllocationStrategy {
public:
    ParkingSpot* find(const std::vector<std::unique_ptr<ParkingSpot>>& spots, VehicleType type) override {
        for (SpotType want : fittingSpots(type))   // tightest spot type first
            for (auto& s : spots)                  // spots are stored floor by floor
                if (s->type() == want && s->isFree()) return s.get();
        return nullptr;
    }
};

// Strategy: how much to charge.
class PricingStrategy {
public:
    virtual ~PricingStrategy() = default;
    virtual double fee(const Ticket& t, long exitMinute) const = 0;
};

class HourlyPricing : public PricingStrategy {
public:
    double fee(const Ticket& t, long exitMinute) const override {
        long minutes = std::max(1L, exitMinute - t.entryMinute);
        long hours = (minutes + 59) / 60;          // every started hour is charged
        return hours * rate(t.vehicle.type);
    }
private:
    static double rate(VehicleType v) {
        switch (v) {
            case VehicleType::Motorcycle: return 10;
            case VehicleType::Car:        return 20;
            case VehicleType::Truck:      return 40;
        }
        return 0;
    }
};

// Observer: anything that wants free-spot updates.
class ParkingObserver {
public:
    virtual ~ParkingObserver() = default;
    virtual void onAvailabilityChanged(int freeSpots) = 0;
};

class DisplayBoard : public ParkingObserver {
public:
    void onAvailabilityChanged(int freeSpots) override { shown = freeSpots; }
    int shown = -1;
};

class ParkingLot {
public:
    static ParkingLot& instance() {                // Singleton, thread-safe init since C++11
        static ParkingLot lot;
        return lot;
    }
    ParkingLot(const ParkingLot&) = delete;
    ParkingLot& operator=(const ParkingLot&) = delete;

    void addFloor(int floor, int small, int compact, int large) {
        std::lock_guard<std::mutex> lock(m_);
        int id = 0;
        for (int i = 0; i < small; i++)   spots_.push_back(std::make_unique<ParkingSpot>(floor, id++, SpotType::Small));
        for (int i = 0; i < compact; i++) spots_.push_back(std::make_unique<ParkingSpot>(floor, id++, SpotType::Compact));
        for (int i = 0; i < large; i++)   spots_.push_back(std::make_unique<ParkingSpot>(floor, id++, SpotType::Large));
    }
    void setAllocation(std::unique_ptr<SpotAllocationStrategy> s) { std::lock_guard<std::mutex> lock(m_); allocation_ = std::move(s); }
    void setPricing(std::unique_ptr<PricingStrategy> p) { std::lock_guard<std::mutex> lock(m_); pricing_ = std::move(p); }
    void subscribe(ParkingObserver* o) { std::lock_guard<std::mutex> lock(m_); observers_.push_back(o); }

    std::optional<Ticket> park(const Vehicle& v, long nowMinute) {
        std::lock_guard<std::mutex> lock(m_);      // find + assign is atomic: no double booking
        ParkingSpot* spot = allocation_->find(spots_, v.type);
        if (!spot) return std::nullopt;            // lot full for this vehicle type
        spot->assign(v);
        Ticket t{nextTicket_++, v, spot, nowMinute};
        active_.emplace(t.id, t);
        notify();
        return t;
    }

    double unpark(int ticketId, long nowMinute) {
        std::lock_guard<std::mutex> lock(m_);
        auto it = active_.find(ticketId);
        if (it == active_.end()) throw std::invalid_argument("unknown or already used ticket");
        double amount = pricing_->fee(it->second, nowMinute);
        it->second.spot->release();
        active_.erase(it);
        notify();
        return amount;
    }

    int freeSpots() {
        std::lock_guard<std::mutex> lock(m_);
        return freeCount();
    }

private:
    ParkingLot()
        : allocation_(std::make_unique<NearestFirstStrategy>()),
          pricing_(std::make_unique<HourlyPricing>()) {}

    int freeCount() const {
        int n = 0;
        for (auto& s : spots_) n += s->isFree();
        return n;
    }
    void notify() {                                // caller holds m_
        int f = freeCount();
        for (auto* o : observers_) o->onAvailabilityChanged(f);
    }

    std::mutex m_;
    std::vector<std::unique_ptr<ParkingSpot>> spots_;
    std::unordered_map<int, Ticket> active_;
    std::unique_ptr<SpotAllocationStrategy> allocation_;
    std::unique_ptr<PricingStrategy> pricing_;
    std::vector<ParkingObserver*> observers_;
    int nextTicket_ = 1;
};

int main() {
    ParkingLot& lot = ParkingLot::instance();
    lot.addFloor(0, 1, 2, 1);                      // floor 0: 1 small, 2 compact, 1 large
    lot.addFloor(1, 0, 2, 1);                      // floor 1: 2 compact, 1 large  -> 7 spots
    DisplayBoard board;
    lot.subscribe(&board);

    auto bike  = lot.park({"BIKE-1", VehicleType::Motorcycle}, 0);
    auto car   = lot.park({"CAR-1", VehicleType::Car}, 0);
    auto truck = lot.park({"TRUCK-1", VehicleType::Truck}, 10);
    for (auto* t : {&bike, &car, &truck})
        std::cout << "ticket " << (*t)->id << ": " << (*t)->vehicle.plate << " -> floor "
                  << (*t)->spot->floor() << ", " << spotName((*t)->spot->type()) << " spot\n";
    std::cout << "display board: " << board.shown << " free\n";

    double carFee = lot.unpark(car->id, 150);      // 150 min -> 3 started hours x 20
    double truckFee = lot.unpark(truck->id, 60);   // 50 min  -> 1 hour x 40
    std::cout << "car fee: " << carFee << ", truck fee: " << truckFee << "\n";
    try {
        lot.unpark(car->id, 200);
    } catch (const std::exception& e) {
        std::cout << "second exit with same ticket rejected: " << e.what() << "\n";
    }

    // 10 cars arrive at once through different gates; only 6 car-capable spots are free.
    std::atomic<int> parked{0};
    std::vector<std::thread> gates;
    for (int i = 0; i < 10; i++)
        gates.emplace_back([&lot, &parked, i] {
            if (lot.park({"CAR-" + std::to_string(100 + i), VehicleType::Car}, 200)) parked++;
        });
    for (auto& g : gates) g.join();
    std::cout << "concurrent arrivals: " << parked << " of 10 parked, " << lot.freeSpots() << " spots left\n";

    bool ok = bike->spot->type() == SpotType::Small && carFee == 60 && truckFee == 40
              && parked == 6 && lot.freeSpots() == 0 && board.shown == 0;
    std::cout << (ok ? "all checks passed" : "CHECK FAILED") << "\n";
    return ok ? 0 : 1;
}
```

Output:
```text
ticket 1: BIKE-1 -> floor 0, small spot
ticket 2: CAR-1 -> floor 0, compact spot
ticket 3: TRUCK-1 -> floor 0, large spot
display board: 4 free
car fee: 60, truck fee: 40
second exit with same ticket rejected: unknown or already used ticket
concurrent arrivals: 6 of 10 parked, 0 spots left
all checks passed
```

## Interview Questions

> [!question]- The single mutex limits throughput. How would you scale it?
> Lock per floor or per spot type (each with its own free list), so gates looking for different spot types don't contend. Or keep a concurrent queue of free spots per type and pop from it atomically, which makes allocation O(1) as well.

> [!question]- How would you add reservations made in advance?
> Add a `Reservation` (vehicle type, time window), mark reserved spots so the allocation strategy skips them for walk-ins during that window, and convert the reservation into a ticket on arrival. Expire it after a grace period.

> [!question]- How do you handle a lost ticket?
> Look up the active ticket by licence plate (keep a plate → ticket index), charge from the recorded entry time, and optionally add a lost-ticket penalty in a dedicated pricing strategy.

---
[[lld-046-parking-lot-design|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-048-logging-framework-design|Next →]]

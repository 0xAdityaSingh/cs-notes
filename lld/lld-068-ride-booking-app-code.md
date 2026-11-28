---
course: Low-Level Design
module: 13
module_name: "Interview Problems (Part-3)"
order: 68
title: "Ride Booking App Code"
difficulty: Pro
tags: [lld, lld-module-13]
status: todo
---
# Ride Booking App Code

<span class="badge pro">Pro</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 13: Interview Problems (Part-3)</span>

> [!abstract] Concept
> A complete, runnable C++17 implementation of the [[lld-067-ride-booking-app-design|Ride Booking App]]. Matching is a **Strategy** (`NearestDriverStrategy`), fare calculation is a **Strategy** with per-vehicle rates and a surge multiplier, the ride moves through a guarded **state machine**, and drivers are claimed atomically so one driver can't get two rides.

## Key Points

- `MatchingStrategy` interface; `NearestDriverStrategy` picks the closest AVAILABLE driver of the requested vehicle type.
- `FareStrategy` interface; `StandardFare` = base + per-km × distance, × surge, in integer paise.
- `Ride::transition` only allows legal moves (e.g. no COMPLETED before IN_PROGRESS).
- `RideService::requestRide` holds one mutex while matching and claiming, so concurrent requests can't double-book a driver.
- Completing a ride frees the driver and moves them to the drop location.
- The demo books rides, runs concurrent requests and checks no driver is double-booked.

## Example

```cpp
#include <cmath>
#include <iomanip>
#include <iostream>
#include <memory>
#include <mutex>
#include <optional>
#include <string>
#include <thread>
#include <vector>

struct Location {
    double x, y;  // km on a flat grid, enough for the demo
    double distanceTo(const Location& o) const { return std::hypot(x - o.x, y - o.y); }
};

enum class VehicleType { BIKE, SEDAN };
enum class DriverStatus { AVAILABLE, ON_TRIP };
enum class RideStatus { REQUESTED, ACCEPTED, IN_PROGRESS, COMPLETED, CANCELLED };

const char* name(RideStatus s) {
    switch (s) {
        case RideStatus::REQUESTED: return "REQUESTED";
        case RideStatus::ACCEPTED: return "ACCEPTED";
        case RideStatus::IN_PROGRESS: return "IN_PROGRESS";
        case RideStatus::COMPLETED: return "COMPLETED";
        default: return "CANCELLED";
    }
}

struct Driver {
    std::string id;
    VehicleType type;
    Location loc;
    DriverStatus status = DriverStatus::AVAILABLE;
};

struct Ride {
    int id;
    std::string rider;
    Driver* driver = nullptr;
    Location pickup, drop;
    VehicleType type;
    RideStatus status = RideStatus::REQUESTED;
    long fare = 0;  // paise

    bool transition(RideStatus next) {
        bool ok =
            (status == RideStatus::REQUESTED && (next == RideStatus::ACCEPTED || next == RideStatus::CANCELLED)) ||
            (status == RideStatus::ACCEPTED && (next == RideStatus::IN_PROGRESS || next == RideStatus::CANCELLED)) ||
            (status == RideStatus::IN_PROGRESS && next == RideStatus::COMPLETED);
        if (ok) status = next;
        return ok;
    }
};

// Strategy: who gets the ride
struct MatchingStrategy {
    virtual ~MatchingStrategy() = default;
    virtual Driver* match(const Ride& r, std::vector<Driver>& drivers) = 0;
};
struct NearestDriverStrategy : MatchingStrategy {
    Driver* match(const Ride& r, std::vector<Driver>& drivers) override {
        Driver* best = nullptr;
        for (auto& d : drivers) {
            if (d.status != DriverStatus::AVAILABLE || d.type != r.type) continue;
            if (!best || d.loc.distanceTo(r.pickup) < best->loc.distanceTo(r.pickup)) best = &d;
        }
        return best;
    }
};

// Strategy: how much it costs
struct FareStrategy {
    virtual ~FareStrategy() = default;
    virtual long calculate(const Ride& r) = 0;
};
struct StandardFare : FareStrategy {
    double surge = 1.0;
    long calculate(const Ride& r) override {
        long base = r.type == VehicleType::BIKE ? 2000 : 5000;    // paise
        long perKm = r.type == VehicleType::BIKE ? 800 : 1500;
        double km = r.pickup.distanceTo(r.drop);
        return std::lround((base + perKm * km) * surge);
    }
};

class RideService {
public:
    RideService(std::unique_ptr<MatchingStrategy> m, std::unique_ptr<FareStrategy> f)
        : matcher_(std::move(m)), fare_(std::move(f)) {}

    void addDriver(Driver d) { drivers_.push_back(std::move(d)); }

    std::optional<int> requestRide(const std::string& rider, Location from, Location to, VehicleType type) {
        std::lock_guard<std::mutex> g(m_);  // match + claim atomically
        Ride r{static_cast<int>(rides_.size()) + 1, rider, nullptr, from, to, type};
        Driver* d = matcher_->match(r, drivers_);
        if (!d) return std::nullopt;
        d->status = DriverStatus::ON_TRIP;
        r.driver = d;
        r.transition(RideStatus::ACCEPTED);
        rides_.push_back(r);
        return r.id;
    }

    bool startRide(int id) {
        std::lock_guard<std::mutex> g(m_);
        return rides_[id - 1].transition(RideStatus::IN_PROGRESS);
    }

    long completeRide(int id) {
        std::lock_guard<std::mutex> g(m_);
        Ride& r = rides_[id - 1];
        if (!r.transition(RideStatus::COMPLETED)) return -1;
        r.fare = fare_->calculate(r);
        r.driver->status = DriverStatus::AVAILABLE;
        r.driver->loc = r.drop;
        return r.fare;
    }

    const Ride& ride(int id) {
        std::lock_guard<std::mutex> g(m_);
        return rides_[id - 1];
    }

private:
    std::mutex m_;
    std::vector<Driver> drivers_;   // fixed after setup, so pointers stay valid
    std::vector<Ride> rides_;
    std::unique_ptr<MatchingStrategy> matcher_;
    std::unique_ptr<FareStrategy> fare_;
};

int main() {
    RideService svc(std::make_unique<NearestDriverStrategy>(), std::make_unique<StandardFare>());
    svc.addDriver({"d1", VehicleType::SEDAN, {0, 0}});
    svc.addDriver({"d2", VehicleType::SEDAN, {5, 5}});
    svc.addDriver({"d3", VehicleType::BIKE, {1, 1}});
    svc.addDriver({"d4", VehicleType::SEDAN, {9, 9}});

    auto id = svc.requestRide("riya", {4, 4}, {7, 8}, VehicleType::SEDAN);
    std::cout << "ride " << *id << " driver=" << svc.ride(*id).driver->id
              << " status=" << name(svc.ride(*id).status) << std::endl;      // d2 is nearest
    std::cout << "complete before start allowed? " << (svc.completeRide(*id) >= 0) << std::endl;
    svc.startRide(*id);
    long fare = svc.completeRide(*id);
    std::cout << "fare=Rs " << fare / 100 << "." << std::setw(2) << std::setfill('0') << fare % 100 << std::setfill(' ')
              << " status=" << name(svc.ride(*id).status) << std::endl;      // 5 km sedan

    // Concurrent requests: 3 sedan drivers, 6 riders -> exactly 3 rides, no double-booking
    std::vector<std::thread> ts;
    std::mutex outM;
    std::vector<std::string> assigned;
    for (int i = 0; i < 6; i++) {
        ts.emplace_back([&, i] {
            auto rid = svc.requestRide("r" + std::to_string(i), {double(i), 0}, {double(i), 3}, VehicleType::SEDAN);
            if (rid) {
                std::lock_guard<std::mutex> g(outM);
                assigned.push_back(svc.ride(*rid).driver->id);
            }
        });
    }
    for (auto& t : ts) t.join();
    std::cout << "concurrent rides booked=" << assigned.size() << " (3 sedan drivers)" << std::endl;
    bool unique = true;
    for (size_t i = 0; i < assigned.size(); i++)
        for (size_t j = i + 1; j < assigned.size(); j++)
            if (assigned[i] == assigned[j]) unique = false;
    std::cout << "no driver double-booked: " << unique << std::endl;
    return (assigned.size() == 3 && unique && fare == 12500) ? 0 : 1;
}
```

The first ride's sedan fare: base Rs 50 + Rs 15/km × 5 km = **Rs 125.00** (12500 paise), with surge 1.0.

## Interview Questions

> [!question]- Why put matching behind a MatchingStrategy interface?
> Matching rules change often (nearest, best rated, lowest ETA, pooled rides) and may differ by city. With Strategy, RideService depends only on the interface, so a new rule is a new class swapped in through the constructor without editing the service (Open/Closed Principle).

> [!question]- How does the code prevent a driver from being assigned twice?
> Matching and claiming (setting status to ON_TRIP) happen under one mutex, so no other request can see the driver as AVAILABLE in between. At scale you'd replace the global mutex with a per-driver atomic compare-and-set or a conditional database update.

> [!question]- Why guard ride state transitions?
> Invalid jumps like completing a ride that never started would charge riders wrongly or leave drivers stuck. Centralising the allowed transitions in one method (or a State pattern) makes illegal states unrepresentable through the API.

---
[[lld-067-ride-booking-app-design|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-069-music-streaming-platform-design|Next →]]

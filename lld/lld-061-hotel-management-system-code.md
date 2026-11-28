---
course: Low-Level Design
module: 12
module_name: "Interview Problems (Part-2)"
order: 61
title: "Hotel Management System Code"
difficulty: Pro
tags: [lld, lld-module-12]
status: todo
---
# Hotel Management System Code

<span class="badge pro">Pro</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 12: Interview Problems (Part-2)</span>

> [!abstract] Concept
> The code implements the booking service from the design: rooms live in a `Hotel`, bookings are stored per room, availability is an **overlap check over half-open date ranges**, and checkout computes the bill and charges it through a **payment strategy**. A per-service mutex guards booking so two concurrent requests can't take the same room.

## Key Points

- Days are plain integers (day 0, day 1, …) to keep the demo deterministic; swap in real dates later.
- `Booking::overlaps` uses `in < otherOut && otherIn < out` so check-out day is bookable.
- Only `RESERVED` and `CHECKED_IN` bookings block a room; cancelled and checked-out ones don't.
- `book()` re-checks availability under the mutex, so search results can be stale without causing double booking.
- Payment is a `PaymentStrategy` passed in at checkout, so new methods need no change to the service.
- Invalid transitions (cancelling a checked-in booking, checking out twice) throw, keeping the lifecycle consistent.

## Example

```cpp
#include <iostream>
#include <map>
#include <memory>
#include <mutex>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;

enum class RoomType { SINGLE, DOUBLE, SUITE };
enum class Status { RESERVED, CHECKED_IN, CHECKED_OUT, CANCELLED };
string typeName(RoomType t) { return t == RoomType::SINGLE ? "SINGLE" : t == RoomType::DOUBLE ? "DOUBLE" : "SUITE"; }

struct Room { int number; RoomType type; int pricePerNight; };
struct Guest { string id, name; };

struct Booking {
    int id; Room* room; Guest guest; int in, out; Status status = Status::RESERVED;
    bool active() const { return status == Status::RESERVED || status == Status::CHECKED_IN; }
    bool overlaps(int a, int b) const { return in < b && a < out; }   // half-open [in, out)
    int nights() const { return out - in; }
};

class PaymentStrategy {
public:
    virtual ~PaymentStrategy() = default;
    virtual bool pay(int amount) = 0;
};
class CardPayment : public PaymentStrategy {
public:
    bool pay(int amount) override { cout << "    charged " << amount << " to card\n"; return true; }
};
class CashPayment : public PaymentStrategy {
public:
    bool pay(int amount) override { cout << "    received " << amount << " in cash\n"; return true; }
};

class Hotel {
public:
    vector<Room> rooms;
    void addRoom(int n, RoomType t, int price) { rooms.push_back({n, t, price}); }
};

class BookingService {
    Hotel& hotel;
    map<int, Booking> bookings;   // id -> booking
    int nextId = 1;
    mutex m;   // ponytail: one lock for all rooms; per-room locks if booking throughput matters

    bool freeLocked(const Room& r, int in, int out) {
        for (auto& [id, b] : bookings)
            if (b.room->number == r.number && b.active() && b.overlaps(in, out)) return false;
        return true;
    }
    Booking& get(int id) {
        auto it = bookings.find(id);
        if (it == bookings.end()) throw runtime_error("no such booking");
        return it->second;
    }
public:
    explicit BookingService(Hotel& h) : hotel(h) {}

    vector<Room*> search(RoomType t, int in, int out) {
        lock_guard<mutex> lk(m);
        vector<Room*> res;
        for (auto& r : hotel.rooms)
            if (r.type == t && freeLocked(r, in, out)) res.push_back(&r);
        return res;
    }
    int book(const Guest& g, int roomNo, int in, int out) {
        if (in >= out) throw invalid_argument("check-out must be after check-in");
        lock_guard<mutex> lk(m);
        for (auto& r : hotel.rooms)
            if (r.number == roomNo) {
                if (!freeLocked(r, in, out)) throw runtime_error("room " + to_string(roomNo) + " already booked");
                int id = nextId++;
                bookings.emplace(id, Booking{id, &r, g, in, out});
                return id;
            }
        throw runtime_error("no such room");
    }
    void cancel(int id) {
        lock_guard<mutex> lk(m);
        Booking& b = get(id);
        if (b.status != Status::RESERVED) throw runtime_error("only reserved bookings can be cancelled");
        b.status = Status::CANCELLED;
    }
    void checkIn(int id) {
        lock_guard<mutex> lk(m);
        Booking& b = get(id);
        if (b.status != Status::RESERVED) throw runtime_error("cannot check in");
        b.status = Status::CHECKED_IN;
    }
    int checkOut(int id, PaymentStrategy& pay) {
        lock_guard<mutex> lk(m);
        Booking& b = get(id);
        if (b.status != Status::CHECKED_IN) throw runtime_error("cannot check out");
        int bill = b.nights() * b.room->pricePerNight;
        if (!pay.pay(bill)) throw runtime_error("payment failed");
        b.status = Status::CHECKED_OUT;
        return bill;
    }
};

void show(const vector<Room*>& rs) {
    cout << "    available:";
    for (auto* r : rs) cout << " " << r->number;
    cout << (rs.empty() ? " none" : "") << "\n";
}

int main() {
    Hotel hotel;
    hotel.addRoom(101, RoomType::SINGLE, 2000);
    hotel.addRoom(201, RoomType::DOUBLE, 3500);
    hotel.addRoom(202, RoomType::DOUBLE, 3500);
    hotel.addRoom(301, RoomType::SUITE, 8000);
    BookingService svc(hotel);
    Guest asha{"G1", "Asha"}, ravi{"G2", "Ravi"}, meera{"G3", "Meera"};

    cout << "Search DOUBLE days 5-8:\n"; show(svc.search(RoomType::DOUBLE, 5, 8));
    int b1 = svc.book(asha, 201, 5, 8);
    cout << "Asha booked 201 (#" << b1 << ")\n";
    try { svc.book(ravi, 201, 7, 9); } catch (exception& e) { cout << "Ravi 201 days 7-9: " << e.what() << "\n"; }
    int b2 = svc.book(ravi, 201, 8, 10);   // check-out day is free
    cout << "Ravi booked 201 days 8-10 (#" << b2 << ")\n";
    cout << "Search DOUBLE days 6-9:\n"; show(svc.search(RoomType::DOUBLE, 6, 9));

    int b3 = svc.book(meera, 301, 1, 3);
    svc.cancel(b3);
    cout << "Meera cancelled suite; search SUITE days 1-3:\n"; show(svc.search(RoomType::SUITE, 1, 3));

    svc.checkIn(b1);
    CardPayment card;
    cout << "Asha checks out:\n";
    int bill1 = svc.checkOut(b1, card);
    cout << "    bill = " << bill1 << "\n";
    try { svc.cancel(b1); } catch (exception& e) { cout << "Cancel after checkout: " << e.what() << "\n"; }

    svc.checkIn(b2);
    CashPayment cash;
    cout << "Ravi checks out:\n";
    int bill2 = svc.checkOut(b2, cash);
    cout << "    bill = " << bill2 << "\n";
}
```

## Interview Questions

> [!question]- How would you add dynamic pricing (weekends, seasons)?
> Introduce a `PricingStrategy` interface with `price(room, day)`, sum it over each night at checkout, and inject the strategy into the service. Existing booking logic stays the same.

> [!question]- How would you scale the single mutex?
> Use a lock per room (a map of room number to mutex), since bookings for different rooms never conflict. In a database-backed system, rely on row locks or an exclusion constraint on (room, date range).

> [!question]- How would you add a waitlist when no room is available?
> Store waitlist requests per room type and date range. When a booking is cancelled, the service (as a subject) notifies observers; a waitlist handler tries to book for the first matching request and notifies that guest.

---
[[lld-060-hotel-management-system-design|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-062-elevator-system-design|Next →]]

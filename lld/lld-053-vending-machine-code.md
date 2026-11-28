---
course: Low-Level Design
module: 11
module_name: "Interview Problems (Part-1)"
order: 53
title: "Vending Machine Code"
difficulty: Pro
tags: [lld, lld-module-11]
status: todo
---
# Vending Machine Code

<span class="badge pro">Pro</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 11: Interview Problems (Part-1)</span>

> [!abstract] Concept
> The code implements the [[lld-052-vending-machine-design|vending machine design]] with the **State pattern**. `VendingMachine` holds the balance, inventory and a pointer to the current `State`. Each state class (`IdleState`, `HasMoneyState`, `DispensingState`) implements the same interface and switches the machine to the next state. Change is returned greedily from the coin denominations.

## Key Points

- State objects are created once and reused; the machine just swaps a pointer, so transitions are cheap.
- Money is stored in **cents as integers**, never floating point, to avoid rounding errors.
- `Inventory` is a separate class so stock management can change without touching state logic.
- Invalid actions (e.g. inserting a coin before selecting) are rejected by the current state with a message instead of crashing.
- Change is computed greedily over sorted denominations (25, 10, 5, 1).
- Cancel in `HasMoneyState` refunds the full balance and returns to Idle.

## Example

```cpp
#include <iostream>
#include <map>
#include <string>
#include <vector>
using namespace std;

enum class Coin { PENNY = 1, NICKEL = 5, DIME = 10, QUARTER = 25 };

struct Product { string name; int price; int qty; };

class Inventory {
    map<string, Product> slots;
public:
    void restock(const string& code, const string& name, int price, int qty) {
        auto& p = slots[code];
        p.name = name; p.price = price; p.qty += qty;
    }
    bool has(const string& code) const { auto it = slots.find(code); return it != slots.end() && it->second.qty > 0; }
    const Product& get(const string& code) const { return slots.at(code); }
    void reduce(const string& code) { slots.at(code).qty--; }
};

class VendingMachine;

class State {
public:
    virtual ~State() = default;
    virtual void select(VendingMachine&, const string&) { cout << "  [rejected] can't select now\n"; }
    virtual void insert(VendingMachine&, Coin) { cout << "  [rejected] can't insert now\n"; }
    virtual void cancel(VendingMachine&) { cout << "  [rejected] nothing to cancel\n"; }
};

class IdleState : public State {
public:
    void select(VendingMachine& m, const string& code) override;
};
class HasMoneyState : public State {
public:
    void insert(VendingMachine& m, Coin c) override;
    void cancel(VendingMachine& m) override;
};
class DispensingState : public State {
public:
    void dispense(VendingMachine& m);
};

class VendingMachine {
public:
    Inventory inventory;
    int balance = 0;
    string selected;
    IdleState idle; HasMoneyState hasMoney; DispensingState dispensing;
    State* state = &idle;

    void select(const string& code) { cout << "select " << code << "\n"; state->select(*this, code); }
    void insert(Coin c) { cout << "insert " << int(c) << "c\n"; state->insert(*this, c); }
    void cancel() { cout << "cancel\n"; state->cancel(*this); }

    static vector<int> change(int amount) {
        vector<int> coins;
        for (int d : {25, 10, 5, 1})
            while (amount >= d) { coins.push_back(d); amount -= d; }
        return coins;
    }
};

void IdleState::select(VendingMachine& m, const string& code) {
    if (!m.inventory.has(code)) { cout << "  sold out or unknown: " << code << "\n"; return; }
    m.selected = code;
    cout << "  selected " << m.inventory.get(code).name << ", price " << m.inventory.get(code).price << "c\n";
    m.state = &m.hasMoney;
}

void HasMoneyState::insert(VendingMachine& m, Coin c) {
    m.balance += int(c);
    int price = m.inventory.get(m.selected).price;
    cout << "  balance " << m.balance << "c of " << price << "c\n";
    if (m.balance >= price) {
        m.state = &m.dispensing;
        m.dispensing.dispense(m);
    }
}

void HasMoneyState::cancel(VendingMachine& m) {
    cout << "  refund " << m.balance << "c\n";
    m.balance = 0; m.selected.clear();
    m.state = &m.idle;
}

void DispensingState::dispense(VendingMachine& m) {
    const Product& p = m.inventory.get(m.selected);
    int extra = m.balance - p.price;
    m.inventory.reduce(m.selected);
    cout << "  dispensed " << p.name << "; change:";
    for (int c : VendingMachine::change(extra)) cout << " " << c;
    cout << (extra ? "\n" : " none\n");
    m.balance = 0; m.selected.clear();
    m.state = &m.idle;
}

int main() {
    VendingMachine vm;
    vm.inventory.restock("A1", "Chips", 65, 2);
    vm.inventory.restock("B1", "Soda", 100, 0);

    vm.insert(Coin::QUARTER);           // rejected: nothing selected
    vm.select("B1");                    // sold out
    vm.select("A1");
    vm.insert(Coin::QUARTER);
    vm.insert(Coin::QUARTER);
    vm.insert(Coin::QUARTER);           // 75 >= 65 -> dispense, change 10

    vm.select("A1");
    vm.insert(Coin::DIME);
    vm.cancel();                        // refund 10
}
```

## Interview Questions

> [!question]- How would you add a Maintenance state where the machine rejects customers?
> Add a `MaintenanceState` whose methods reject everything, plus operator actions to enter and leave it. Because each state is its own class, existing states don't change.

> [!question]- How do you make the machine safe if two users press buttons at once (e.g. a touchscreen kiosk with remote orders)?
> Serialize all actions through the machine with a mutex (or a single command queue processed by one thread), so state transitions and balance updates are atomic.

> [!question]- How would you track the machine's own coin inventory for change?
> Keep a `map<Coin, int>` cash box. Add inserted coins to it, and compute change using only coins available (bounded greedy or DP). If change is impossible, refuse the sale and refund.

---
[[lld-052-vending-machine-design|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-054-task-management-system-design|Next →]]

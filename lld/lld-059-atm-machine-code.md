---
course: Low-Level Design
module: 12
module_name: "Interview Problems (Part-2)"
order: 59
title: "ATM Machine Code"
difficulty: Pro
tags: [lld, lld-module-12]
status: todo
---
# ATM Machine Code

<span class="badge pro">Pro</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 12: Interview Problems (Part-2)</span>

> [!abstract] Concept
> The code follows the design directly: an `ATM` context object delegates every user action to its current `ATMState`; the states call a `BankService` for PIN checks and money movement; and a `CashDispenser` built from a chain of `NoteHandler`s works out and hands out the notes. Withdrawal first checks the dispenser can make the amount, then debits, then dispenses.

## Key Points

- States are stateless singletons-by-value inside the `ATM` (one object each), so switching state is a pointer swap.
- `canDispense` runs the chain on a **copy** of the note counts, so a failed check never changes stock.
- Wrong-PIN attempts are tracked per card session; the third failure retains the card and returns to Idle.
- The bank keeps balances; the ATM never stores PINs or balances itself.
- Amounts are integers (rupees) to avoid floating-point money errors.
- Every operation returns or prints a clear result so the demo shows each flow.

## Example

```cpp
#include <iostream>
#include <map>
#include <memory>
#include <string>
#include <vector>
using namespace std;

struct Card { string number, accountId; };

class BankService {
    map<string, int> balance;   // accountId -> balance
    map<string, string> pins;   // card number -> pin
public:
    void open(const string& acc, const string& card, const string& pin, int amount) {
        balance[acc] = amount; pins[card] = pin;
    }
    bool verifyPin(const Card& c, const string& pin) { return pins[c.number] == pin; }
    int getBalance(const string& acc) { return balance[acc]; }
    bool debit(const string& acc, int amt) {
        if (balance[acc] < amt) return false;
        balance[acc] -= amt; return true;
    }
    void credit(const string& acc, int amt) { balance[acc] += amt; }
};

// Chain of Responsibility: each handler gives out its own denomination.
class NoteHandler {
public:
    int denom, count;
    NoteHandler* next = nullptr;
    NoteHandler(int d, int c) : denom(d), count(c) {}
    // plan: how many of each note to give; returns leftover amount
    int plan(int amount, map<int, int>& out) {
        int use = min(amount / denom, count);
        if (use) out[denom] = use;
        amount -= use * denom;
        return next ? next->plan(amount, out) : amount;
    }
};

class CashDispenser {
    vector<unique_ptr<NoteHandler>> handlers;
public:
    CashDispenser(vector<pair<int, int>> notes) {   // sorted high to low
        for (auto [d, c] : notes) handlers.push_back(make_unique<NoteHandler>(d, c));
        for (size_t i = 0; i + 1 < handlers.size(); i++) handlers[i]->next = handlers[i + 1].get();
    }
    bool canDispense(int amount, map<int, int>& plan) {
        plan.clear();
        return handlers.front()->plan(amount, plan) == 0;   // planning doesn't change stock
    }
    void dispense(const map<int, int>& plan) {
        for (auto& h : handlers) if (plan.count(h->denom)) h->count -= plan.at(h->denom);
        for (auto it = plan.rbegin(); it != plan.rend(); ++it)
            cout << "    dispensed " << it->second << " x " << it->first << "\n";
    }
};

class ATM;
class ATMState {
public:
    virtual ~ATMState() = default;
    virtual void insertCard(ATM&, const Card&) { cout << "  not allowed now\n"; }
    virtual void enterPin(ATM&, const string&) { cout << "  not allowed now\n"; }
    virtual void withdraw(ATM&, int) { cout << "  not allowed now\n"; }
    virtual void checkBalance(ATM&) { cout << "  not allowed now\n"; }
    virtual void ejectCard(ATM&) { cout << "  no card\n"; }
    virtual string name() const = 0;
};

class ATM {
public:
    BankService& bank;
    CashDispenser dispenser;
    Card card;
    int wrongPins = 0;
    ATMState* state;
    unique_ptr<ATMState> idle, hasCard, authed;
    ATM(BankService& b, CashDispenser d);
    void setState(ATMState* s) { state = s; cout << "  [state -> " << s->name() << "]\n"; }
    void insertCard(const Card& c) { state->insertCard(*this, c); }
    void enterPin(const string& p) { state->enterPin(*this, p); }
    void withdraw(int amt) { state->withdraw(*this, amt); }
    void checkBalance() { state->checkBalance(*this); }
    void ejectCard() { state->ejectCard(*this); }
};

class IdleState : public ATMState {
public:
    string name() const override { return "Idle"; }
    void insertCard(ATM& atm, const Card& c) override {
        atm.card = c; atm.wrongPins = 0;
        cout << "  card " << c.number << " inserted\n";
        atm.setState(atm.hasCard.get());
    }
};

class HasCardState : public ATMState {
public:
    string name() const override { return "HasCard"; }
    void enterPin(ATM& atm, const string& pin) override {
        if (atm.bank.verifyPin(atm.card, pin)) { cout << "  PIN ok\n"; atm.setState(atm.authed.get()); return; }
        if (++atm.wrongPins == 3) { cout << "  3 wrong PINs: card retained\n"; atm.setState(atm.idle.get()); return; }
        cout << "  wrong PIN (" << atm.wrongPins << "/3)\n";
    }
    void ejectCard(ATM& atm) override { cout << "  card ejected\n"; atm.setState(atm.idle.get()); }
};

class AuthenticatedState : public ATMState {
public:
    string name() const override { return "Authenticated"; }
    void checkBalance(ATM& atm) override {
        cout << "  balance: " << atm.bank.getBalance(atm.card.accountId) << "\n";
    }
    void withdraw(ATM& atm, int amt) override {
        map<int, int> plan;
        if (!atm.dispenser.canDispense(amt, plan)) { cout << "  cannot dispense " << amt << " with notes in stock\n"; return; }
        if (!atm.bank.debit(atm.card.accountId, amt)) { cout << "  insufficient funds for " << amt << "\n"; return; }
        cout << "  withdrawing " << amt << "\n";
        atm.dispenser.dispense(plan);
    }
    void ejectCard(ATM& atm) override { cout << "  card ejected\n"; atm.setState(atm.idle.get()); }
};

ATM::ATM(BankService& b, CashDispenser d)
    : bank(b), dispenser(std::move(d)),
      idle(make_unique<IdleState>()), hasCard(make_unique<HasCardState>()), authed(make_unique<AuthenticatedState>()) {
    state = idle.get();
}

int main() {
    BankService bank;
    bank.open("ACC1", "4111", "1234", 10000);
    ATM atm(bank, CashDispenser({{2000, 5}, {500, 10}, {100, 20}}));
    Card card{"4111", "ACC1"};

    cout << "Withdraw before card:\n"; atm.withdraw(500);
    cout << "Normal session:\n";
    atm.insertCard(card);
    atm.enterPin("0000");
    atm.enterPin("1234");
    atm.checkBalance();
    atm.withdraw(3600);            // 1x2000 + 3x500 + 1x100
    atm.withdraw(150);             // not a multiple of 100
    atm.withdraw(8000);            // dispensable, but balance is only 6400
    atm.checkBalance();
    atm.ejectCard();
    cout << "Locked card:\n";
    atm.insertCard(card);
    atm.enterPin("1"); atm.enterPin("2"); atm.enterPin("3");
    atm.checkBalance();            // back in Idle
}
```

## Interview Questions

> [!question]- How would you add a deposit feature?
> Add `deposit(amount)` to `ATMState` (rejected by default), implement it in `AuthenticatedState` by crediting the account through `BankService` after the cash-acceptor counts the notes, and optionally add the notes to the dispenser's stock.

> [!question]- How would you support multiple banks or card networks?
> Put `BankService` behind an interface and pick the implementation by the card's issuer prefix (a factory or registry). The ATM code doesn't change; only the routing does.

> [!question]- What if two ATMs withdraw from the same account at the same time?
> The bank must make debit atomic: a database transaction with a row lock or a conditional update (`UPDATE ... SET balance = balance - x WHERE balance >= x`). The ATM side just treats a failed debit as insufficient funds.

---
[[lld-058-atm-machine-design|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-060-hotel-management-system-design|Next →]]

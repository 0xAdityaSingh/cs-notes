---
course: Low-Level Design
module: 13
module_name: "Interview Problems (Part-3)"
order: 66
title: "Digital Wallet Code"
difficulty: Pro
tags: [lld, lld-module-13]
status: todo
---
# Digital Wallet Code

<span class="badge pro">Pro</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 13: Interview Problems (Part-3)</span>

> [!abstract] Concept
> A complete, runnable C++17 implementation of the [[lld-064-digital-wallet-design|Digital Wallet]]. Wallets hold integer balances (paise). Transfers are **atomic, thread-safe and deadlock-free** (both wallet mutexes taken with `std::scoped_lock`), **idempotent** (a repeated request id returns the original result), and every attempt is recorded as a `Transaction`. Top-ups go through a **Strategy** (`PaymentMethod`), and an **Observer** notifies users.

## Key Points

- `Wallet` owns a `std::mutex`; `credit` / `debit` assume the caller holds it.
- `WalletService::transfer` locks both wallets via `std::scoped_lock` → no deadlock for A→B and B→A in parallel.
- Idempotency map `requestId → Transaction`, guarded by its own mutex.
- Failed transfers (insufficient funds, same wallet, bad amount) are still recorded with status FAILED.
- `PaymentMethod` interface with `CardPayment` / `UpiPayment` (Strategy).
- `WalletObserver` interface for notifications (Observer).
- The demo runs 8 threads of crossed transfers and asserts the total money is unchanged.

## Example

```cpp
#include <atomic>
#include <iostream>
#include <map>
#include <memory>
#include <mutex>
#include <string>
#include <thread>
#include <vector>

enum class TxnStatus { SUCCESS, FAILED };

struct Transaction {
    std::string id, from, to;
    long amount;
    TxnStatus status;
    std::string reason;
};

class Wallet {
public:
    explicit Wallet(std::string id) : id_(std::move(id)) {}
    const std::string& id() const { return id_; }
    long balance() const { return balance_; }
    std::mutex& mtx() { return m_; }
    void credit(long amt) { balance_ += amt; }            // caller holds the lock
    bool debit(long amt) {                                // caller holds the lock
        if (balance_ < amt) return false;
        balance_ -= amt;
        return true;
    }
private:
    std::string id_;
    long balance_ = 0;
    std::mutex m_;
};

// Strategy: how money enters the wallet
struct PaymentMethod {
    virtual ~PaymentMethod() = default;
    virtual bool charge(long amt) = 0;
    virtual std::string name() const = 0;
};
struct CardPayment : PaymentMethod {
    bool charge(long) override { return true; }
    std::string name() const override { return "card"; }
};
struct UpiPayment : PaymentMethod {
    bool charge(long) override { return true; }
    std::string name() const override { return "upi"; }
};

// Observer: who hears about money movement
struct WalletObserver {
    virtual ~WalletObserver() = default;
    virtual void onTransaction(const Transaction& t) = 0;
};
struct CountingNotifier : WalletObserver {
    std::atomic<int> sent{0};
    void onTransaction(const Transaction& t) override {
        if (t.status == TxnStatus::SUCCESS) sent += 2;  // one message to each side
    }
};

class WalletService {
public:
    Wallet& createWallet(const std::string& userId) {
        std::lock_guard<std::mutex> g(walletsM_);
        auto& w = wallets_[userId];
        if (!w) w = std::make_unique<Wallet>(userId);
        return *w;
    }

    void subscribe(WalletObserver* o) { observers_.push_back(o); }

    bool addMoney(const std::string& userId, long amt, PaymentMethod& pm) {
        if (amt <= 0 || !pm.charge(amt)) return false;
        Wallet& w = get(userId);
        std::lock_guard<std::mutex> g(w.mtx());
        w.credit(amt);
        return true;
    }

    Transaction transfer(const std::string& fromId, const std::string& toId,
                         long amt, const std::string& requestId) {
        {
            std::lock_guard<std::mutex> g(txnM_);
            auto it = done_.find(requestId);
            if (it != done_.end()) return it->second;   // idempotent retry
        }
        Transaction t{requestId, fromId, toId, amt, TxnStatus::FAILED, ""};
        if (amt <= 0) t.reason = "invalid amount";
        else if (fromId == toId) t.reason = "same wallet";
        else {
            Wallet& a = get(fromId);
            Wallet& b = get(toId);
            std::scoped_lock lock(a.mtx(), b.mtx());     // deadlock-free for any order
            if (a.debit(amt)) { b.credit(amt); t.status = TxnStatus::SUCCESS; }
            else t.reason = "insufficient balance";
        }
        {
            std::lock_guard<std::mutex> g(txnM_);
            auto [it, inserted] = done_.emplace(requestId, t);
            if (!inserted) return it->second;            // a concurrent duplicate won
            history_.push_back(t);
        }
        for (auto* o : observers_) o->onTransaction(t);
        return t;
    }

    long balance(const std::string& userId) {
        Wallet& w = get(userId);
        std::lock_guard<std::mutex> g(w.mtx());
        return w.balance();
    }

    size_t historySize() {
        std::lock_guard<std::mutex> g(txnM_);
        return history_.size();
    }

private:
    Wallet& get(const std::string& userId) {
        std::lock_guard<std::mutex> g(walletsM_);
        return *wallets_.at(userId);
    }
    std::mutex walletsM_, txnM_;
    std::map<std::string, std::unique_ptr<Wallet>> wallets_;
    std::map<std::string, Transaction> done_;
    std::vector<Transaction> history_;
    std::vector<WalletObserver*> observers_;
};

int main() {
    WalletService svc;
    CountingNotifier notifier;
    svc.subscribe(&notifier);
    svc.createWallet("alice");
    svc.createWallet("bob");

    CardPayment card;
    UpiPayment upi;
    svc.addMoney("alice", 100000, card);   // Rs 1000.00 in paise
    svc.addMoney("bob", 50000, upi);       // Rs 500.00

    // Idempotency: the same request id twice moves money once
    auto t1 = svc.transfer("alice", "bob", 2500, "req-1");
    auto t2 = svc.transfer("alice", "bob", 2500, "req-1");
    std::cout << "req-1 status=" << (t1.status == TxnStatus::SUCCESS ? "SUCCESS" : "FAILED")
              << " retry same id=" << (t2.id == t1.id) << std::endl;

    // Insufficient balance is recorded as FAILED
    auto t3 = svc.transfer("bob", "alice", 10000000, "req-2");
    std::cout << "req-2 status=FAILED reason=" << t3.reason << std::endl;

    // Crossed concurrent transfers: no deadlock, no lost money
    std::vector<std::thread> ts;
    for (int i = 0; i < 4; i++) {
        ts.emplace_back([&svc, i] {
            for (int k = 0; k < 500; k++)
                svc.transfer("alice", "bob", 10, "a" + std::to_string(i) + "-" + std::to_string(k));
        });
        ts.emplace_back([&svc, i] {
            for (int k = 0; k < 500; k++)
                svc.transfer("bob", "alice", 10, "b" + std::to_string(i) + "-" + std::to_string(k));
        });
    }
    for (auto& t : ts) t.join();

    long a = svc.balance("alice"), b = svc.balance("bob");
    std::cout << "alice=" << a << " bob=" << b << " total=" << a + b
              << " history=" << svc.historySize()
              << " notifications=" << notifier.sent << std::endl;
    return (a + b == 150000) ? 0 : 1;   // money is conserved
}
```

## Interview Questions

> [!question]- Why is `std::scoped_lock(a, b)` safe even when another thread locks (b, a)?
> scoped_lock with multiple mutexes uses std::lock's deadlock-avoidance algorithm (try-lock and back off), so the order the arguments are given in doesn't matter. Without it, you'd sort the two wallets by id and lock the smaller id first.

> [!question]- Why check the idempotency map both before and after the transfer?
> The first check returns quickly for a retry of a finished request. The second (emplace) handles a race where two copies of the same request run concurrently: only the first insert is kept and the loser returns the stored result. A production system would reserve the request id first (status PENDING) so the duplicate never moves money.

> [!question]- How would this change with a database instead of in-memory wallets?
> Wrap debit, credit and the transaction insert in one DB transaction. Use `SELECT ... FOR UPDATE` on both wallet rows in id order (pessimistic) or version columns (optimistic), and put a unique constraint on the idempotency key so duplicates fail at the database.

---
[[lld-065-types-of-locking-mechanism|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-067-ride-booking-app-design|Next →]]

---
course: OOPs
kind: practice
module: 2
module_name: "Core Principles of OOPS"
order: 16
title: "Practice (Polymorphism)"
difficulty: Core
tags: [oops, oops-module-2, practice]
status: todo
---
# Practice (Polymorphism)

<span class="badge core">Core</span> <span class="badge topic">Practice</span> <span class="badge topic">Module 2: Core Principles of OOPS</span>

> [!abstract] Problem
> Build a payment system that uses **runtime polymorphism**:
> - An abstract `Payment` with an amount and an abstract method `fee()`, plus a concrete method `total()` that returns `amount + fee()`.
> - `CardPayment` charges a **2%** fee; `UpiPayment` charges **no** fee; `WalletPayment` charges a flat **5** if the amount is under 100, otherwise nothing.
>
> Also add an **overloaded** helper `receipt(Payment p)` and `receipt(Payment p, String note)`.
>
> In `main`, process a card payment of 500, a UPI payment of 500 and a wallet payment of 80 through a single list of `Payment`, then print a receipt with the note `refund later` for the wallet payment. Print amounts with **two decimals**.

## Expected Output

```text
CardPayment: 500.00 + fee 10.00 = 510.00
UpiPayment: 500.00 + fee 0.00 = 500.00
WalletPayment: 80.00 + fee 5.00 = 85.00
WalletPayment: 85.00 (refund later)
```

## Hints

> [!tip]- Hint 1
> Put the shared `total()` logic in the base class and leave only `fee()` abstract (pure `virtual` in C++).

> [!tip]- Hint 2
> Store the objects in a base-type collection (`List<Payment>` / `std::vector<std::unique_ptr<Payment>>`) so each call dispatches to the right `fee()`.

## Approach

> [!note]- Approach
> `total()` is written once in the base class and calls the abstract `fee()`, so each subclass only supplies the part that differs (a template-method style design). Iterating over a list of base references shows dynamic dispatch, and the two `receipt` versions show compile-time overloading.

## Solution

> [!success]- Java
> ```java
> import java.util.List;
>
> public class Main {
>     static abstract class Payment {
>         protected final double amount;
>         Payment(double amount) { this.amount = amount; }
>         abstract double fee();
>         double total() { return amount + fee(); }
>         String name() { return getClass().getSimpleName(); }
>     }
>
>     static class CardPayment extends Payment {
>         CardPayment(double amount) { super(amount); }
>         @Override double fee() { return amount * 0.02; }
>     }
>
>     static class UpiPayment extends Payment {
>         UpiPayment(double amount) { super(amount); }
>         @Override double fee() { return 0; }
>     }
>
>     static class WalletPayment extends Payment {
>         WalletPayment(double amount) { super(amount); }
>         @Override double fee() { return amount < 100 ? 5 : 0; }
>     }
>
>     static void receipt(Payment p) {
>         System.out.printf("%s: %.2f + fee %.2f = %.2f%n", p.name(), p.amount, p.fee(), p.total());
>     }
>
>     static void receipt(Payment p, String note) {
>         System.out.printf("%s: %.2f (%s)%n", p.name(), p.total(), note);
>     }
>
>     public static void main(String[] args) {
>         List<Payment> payments = List.of(new CardPayment(500), new UpiPayment(500), new WalletPayment(80));
>         for (Payment p : payments) receipt(p);
>         receipt(payments.get(2), "refund later");
>     }
> }
> ```

> [!success]- C++
> ```cpp
> #include <iomanip>
> #include <iostream>
> #include <memory>
> #include <string>
> #include <vector>
>
> class Payment {
> protected:
>     double amount;
> public:
>     explicit Payment(double a) : amount(a) {}
>     virtual ~Payment() = default;
>     virtual double fee() const = 0;
>     virtual std::string name() const = 0;
>     double total() const { return amount + fee(); }
>     double getAmount() const { return amount; }
> };
>
> class CardPayment : public Payment {
> public:
>     using Payment::Payment;
>     double fee() const override { return amount * 0.02; }
>     std::string name() const override { return "CardPayment"; }
> };
>
> class UpiPayment : public Payment {
> public:
>     using Payment::Payment;
>     double fee() const override { return 0; }
>     std::string name() const override { return "UpiPayment"; }
> };
>
> class WalletPayment : public Payment {
> public:
>     using Payment::Payment;
>     double fee() const override { return amount < 100 ? 5 : 0; }
>     std::string name() const override { return "WalletPayment"; }
> };
>
> void receipt(const Payment& p) {
>     std::cout << p.name() << ": " << p.getAmount() << " + fee " << p.fee() << " = " << p.total() << "\n";
> }
>
> void receipt(const Payment& p, const std::string& note) {
>     std::cout << p.name() << ": " << p.total() << " (" << note << ")\n";
> }
>
> int main() {
>     std::cout << std::fixed << std::setprecision(2);
>     std::vector<std::unique_ptr<Payment>> payments;
>     payments.push_back(std::make_unique<CardPayment>(500));
>     payments.push_back(std::make_unique<UpiPayment>(500));
>     payments.push_back(std::make_unique<WalletPayment>(80));
>     for (const auto& p : payments) receipt(*p);
>     receipt(*payments[2], "refund later");
> }
> ```

---
[[oops-015-polymorphism|← Prev]] · [[00-oops-index|OOPs]] · [[oops-017-abstraction|Next →]]

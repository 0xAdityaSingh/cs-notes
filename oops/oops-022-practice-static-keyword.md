---
course: OOPs
kind: practice
module: 3
module_name: "Advance OOPS features"
order: 22
title: "Practice (Static Keyword)"
difficulty: Core
tags: [oops, oops-module-3, practice]
status: todo
---
# Practice (Static Keyword)

<span class="badge core">Core</span> <span class="badge topic">Practice</span> <span class="badge topic">Module 3: Advance OOPS features</span>

> [!abstract] Problem
> Write a `BankAccount` class that uses static members.
>
> - A static `interestRate` shared by all accounts, starting at **4%**, with a static method `setInterestRate(double)`.
> - A static counter of accounts created, read with static `getCount()`.
> - Each account has an owner and a balance, and a method `applyInterest()` that adds `balance * interestRate / 100`.
> - In `main`: create accounts for **Mia (10000)** and **Raj (5000)**, apply interest, change the rate to **5%**, apply interest again, then print each balance (2 decimals) and the account count.

## Expected Output

```text
Mia: 10920.00
Raj: 5460.00
Accounts: 2
```

## Hints

> [!tip]- Hint 1
> The rate must be the same for every account, so it's a static field; changing it once affects all accounts at the next `applyInterest()`.

> [!tip]- Hint 2
> Mia: `10000 * 1.04 = 10400`, then `10400 * 1.05 = 10920`.

## Approach

> [!note]- Approach
> Keep per-account data (owner, balance) as instance fields and class-wide data (rate, count) as static fields. The constructor increments the static counter. `setInterestRate` and `getCount` are static because they don't belong to any one account.

## Solution

> [!success]- Java
> ```java
> class BankAccount {
>     private static double interestRate = 4.0;
>     private static int count = 0;
>
>     private final String owner;
>     private double balance;
>
>     BankAccount(String owner, double balance) {
>         this.owner = owner;
>         this.balance = balance;
>         count++;
>     }
>
>     static void setInterestRate(double rate) { interestRate = rate; }
>     static int getCount() { return count; }
>
>     void applyInterest() { balance += balance * interestRate / 100; }
>
>     String summary() { return owner + ": " + String.format("%.2f", balance); }
> }
>
> public class Main {
>     public static void main(String[] args) {
>         BankAccount mia = new BankAccount("Mia", 10000);
>         BankAccount raj = new BankAccount("Raj", 5000);
>         mia.applyInterest();
>         raj.applyInterest();
>         BankAccount.setInterestRate(5.0);
>         mia.applyInterest();
>         raj.applyInterest();
>         System.out.println(mia.summary());
>         System.out.println(raj.summary());
>         System.out.println("Accounts: " + BankAccount.getCount());
>     }
> }
> ```

> [!success]- C++
> ```cpp
> #include <cstdio>
> #include <string>
>
> class BankAccount {
>     inline static double interestRate = 4.0;
>     inline static int count = 0;
>
>     std::string owner;
>     double balance;
> public:
>     BankAccount(std::string o, double b) : owner(std::move(o)), balance(b) { count++; }
>
>     static void setInterestRate(double rate) { interestRate = rate; }
>     static int getCount() { return count; }
>
>     void applyInterest() { balance += balance * interestRate / 100; }
>
>     void print() const { std::printf("%s: %.2f\n", owner.c_str(), balance); }
> };
>
> int main() {
>     BankAccount mia("Mia", 10000), raj("Raj", 5000);
>     mia.applyInterest();
>     raj.applyInterest();
>     BankAccount::setInterestRate(5.0);
>     mia.applyInterest();
>     raj.applyInterest();
>     mia.print();
>     raj.print();
>     std::printf("Accounts: %d\n", BankAccount::getCount());
> }
> ```

---
[[oops-021-static-keyword|← Prev]] · [[00-oops-index|OOPs]] · [[oops-023-inner-classes|Next →]]

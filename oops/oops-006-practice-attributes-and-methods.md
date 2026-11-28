---
course: OOPs
kind: practice
module: 1
module_name: "Introduction to OOPS"
order: 6
title: "Practice (Attributes and Methods)"
difficulty: Core
tags: [oops, oops-module-1, practice]
status: todo
---
# Practice (Attributes and Methods)

<span class="badge core">Core</span> <span class="badge topic">Practice</span> <span class="badge topic">Module 1: Introduction to OOPS</span>

> [!abstract] Problem
> Create a class `BankAccount` with a private `balance` (int, starts at 0) and an `owner` name.
>
> Methods:
> - `deposit(int amount)`: adds the amount only if it's positive.
> - `withdraw(int amount)`: returns `true` and subtracts if the balance is enough; otherwise returns `false` and changes nothing.
> - `getBalance()`: returns the balance.
>
> In `main`, for owner *Asha*: deposit 1000, deposit -50, withdraw 300, withdraw 900, then print the balance. Print the result of each withdrawal.

## Expected Output

```text
Withdraw 300: true
Withdraw 900: false
Asha's balance: 700
```

## Hints

> [!tip]- Hint 1
> `withdraw` must check `amount <= balance` before changing anything.

> [!tip]- Hint 2
> The negative deposit should be silently ignored, so the balance after deposits is 1000.

## Approach

> [!note]- Approach
> Keep `balance` private so only the methods can change it. `deposit` validates the amount, `withdraw` validates both the amount and the available balance and reports success as a boolean. Print the boolean results as `true`/`false` (C++ needs `std::boolalpha` to match Java).

## Solution

> [!success]- Java
> ```java
> public class Main {
>     static class BankAccount {
>         private final String owner;
>         private int balance = 0;
>
>         BankAccount(String owner) { this.owner = owner; }
>
>         void deposit(int amount) {
>             if (amount > 0) balance += amount;
>         }
>
>         boolean withdraw(int amount) {
>             if (amount <= 0 || amount > balance) return false;
>             balance -= amount;
>             return true;
>         }
>
>         int getBalance() { return balance; }
>         String getOwner() { return owner; }
>     }
>
>     public static void main(String[] args) {
>         BankAccount acc = new BankAccount("Asha");
>         acc.deposit(1000);
>         acc.deposit(-50);
>         System.out.println("Withdraw 300: " + acc.withdraw(300));
>         System.out.println("Withdraw 900: " + acc.withdraw(900));
>         System.out.println(acc.getOwner() + "'s balance: " + acc.getBalance());
>     }
> }
> ```

> [!success]- C++
> ```cpp
> #include <iostream>
> #include <string>
>
> class BankAccount {
>     std::string owner;
>     int balance = 0;
> public:
>     explicit BankAccount(std::string owner) : owner(std::move(owner)) {}
>
>     void deposit(int amount) {
>         if (amount > 0) balance += amount;
>     }
>
>     bool withdraw(int amount) {
>         if (amount <= 0 || amount > balance) return false;
>         balance -= amount;
>         return true;
>     }
>
>     int getBalance() const { return balance; }
>     const std::string& getOwner() const { return owner; }
> };
>
> int main() {
>     BankAccount acc("Asha");
>     acc.deposit(1000);
>     acc.deposit(-50);
>     std::cout << std::boolalpha;
>     std::cout << "Withdraw 300: " << acc.withdraw(300) << std::endl;
>     std::cout << "Withdraw 900: " << acc.withdraw(900) << std::endl;
>     std::cout << acc.getOwner() << "'s balance: " << acc.getBalance() << std::endl;
> }
> ```

---
[[oops-005-attributes-and-methods|← Prev]] · [[00-oops-index|OOPs]] · [[oops-007-constructors|Next →]]

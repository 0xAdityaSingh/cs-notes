---
course: OOPs
kind: practice
module: 4
module_name: "Relationships and Object Behaviour"
order: 26
title: "Practice (Composition)"
difficulty: Core
tags: [oops, oops-module-4, practice]
status: todo
---
# Practice (Composition)

<span class="badge core">Core</span> <span class="badge topic">Practice</span> <span class="badge topic">Module 4: Relationships and Object Behaviour</span>

> [!abstract] Problem
> Model a **Computer** that is **composed** of a `Cpu` and a `Ram` module.
>
> - `Cpu(cores).price()` is **400**.
> - `Ram(gb).price()` is **300** below 32 GB and **350** for 32 GB or more.
> - The `Computer` constructor takes `(cores, gb)` and **creates** its own parts; the parts are never passed in or exposed.
> - Add `specs()`, `totalPrice()` and `upgradeRam(gb)`, which replaces the RAM module with a new one.
>
> Create an 8-core, 16 GB computer, print its specs and price, upgrade to 32 GB, and print both again.

## Expected Output

```text
Computer: 8-core CPU, 16 GB RAM
Total price: 700
After upgrade: 8-core CPU, 32 GB RAM
Total price: 750
```

## Hints

> [!tip]- Hint 1
> Composition means the `Computer` constructor does the `new Cpu(...)` / `new Ram(...)` itself. Nobody outside should hold a reference to the parts.

> [!tip]- Hint 2
> `upgradeRam` doesn't modify the old module; it builds a fresh `Ram` and replaces the field. In C++, a by-value member can simply be reassigned.

## Approach

> [!note]- Approach
> Keep `Cpu` and `Ram` as small value classes with a `price()` method. `Computer` holds them as private fields (by value in C++), builds them in its constructor, and only exposes behaviour (`specs`, `totalPrice`, `upgradeRam`), never the parts themselves. Because the parts are owned, the computer controls their whole lifetime, which is what makes this composition rather than aggregation.

## Solution

> [!success]- Java
> ```java
> class Cpu {
>     final int cores;
>     Cpu(int cores) { this.cores = cores; }
>     int price() { return 400; }
> }
>
> class Ram {
>     final int gb;
>     Ram(int gb) { this.gb = gb; }
>     int price() { return gb >= 32 ? 350 : 300; }
> }
>
> class Computer {
>     // composition: the Computer creates its parts and never hands them out
>     private final Cpu cpu;
>     private Ram ram;
>
>     Computer(int cores, int gb) {
>         this.cpu = new Cpu(cores);
>         this.ram = new Ram(gb);
>     }
>
>     String specs() { return cpu.cores + "-core CPU, " + ram.gb + " GB RAM"; }
>     int totalPrice() { return cpu.price() + ram.price(); }
>     void upgradeRam(int gb) { this.ram = new Ram(gb); }   // old module is discarded with it
> }
>
> public class Main {
>     public static void main(String[] args) {
>         Computer pc = new Computer(8, 16);
>         System.out.println("Computer: " + pc.specs());
>         System.out.println("Total price: " + pc.totalPrice());
>
>         pc.upgradeRam(32);
>         System.out.println("After upgrade: " + pc.specs());
>         System.out.println("Total price: " + pc.totalPrice());
>     }
> }
> ```

> [!success]- C++
> ```cpp
> #include <iostream>
> #include <string>
>
> class Cpu {
> public:
>     int cores;
>     explicit Cpu(int c) : cores(c) {}
>     int price() const { return 400; }
> };
>
> class Ram {
> public:
>     int gb;
>     explicit Ram(int g) : gb(g) {}
>     int price() const { return gb >= 32 ? 350 : 300; }
> };
>
> class Computer {
>     // composition: parts are members by value, created and destroyed with the Computer
>     Cpu cpu;
>     Ram ram;
> public:
>     Computer(int cores, int gb) : cpu(cores), ram(gb) {}
>
>     std::string specs() const {
>         return std::to_string(cpu.cores) + "-core CPU, " + std::to_string(ram.gb) + " GB RAM";
>     }
>     int totalPrice() const { return cpu.price() + ram.price(); }
>     void upgradeRam(int gb) { ram = Ram(gb); }
> };
>
> int main() {
>     Computer pc(8, 16);
>     std::cout << "Computer: " << pc.specs() << "\n";
>     std::cout << "Total price: " << pc.totalPrice() << "\n";
>
>     pc.upgradeRam(32);
>     std::cout << "After upgrade: " << pc.specs() << "\n";
>     std::cout << "Total price: " << pc.totalPrice() << "\n";
> }
> ```

---
[[oops-025-association-aggregation-and-composition|← Prev]] · [[00-oops-index|OOPs]] · [[oops-027-object-cloning|Next →]]

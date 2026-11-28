---
course: OOPs
kind: practice
module: 2
module_name: "Core Principles of OOPS"
order: 12
title: "Practice (Access Modifiers)"
difficulty: Core
tags: [oops, oops-module-2, practice]
status: todo
---
# Practice (Access Modifiers)

<span class="badge core">Core</span> <span class="badge topic">Practice</span> <span class="badge topic">Module 2: Core Principles of OOPS</span>

> [!abstract] Problem
> Model a small library with a base class `LibraryItem` and a subclass `Book`:
> - `title` is **public**, `itemId` is **protected**, and `lateFeePerDay` is **private** to `LibraryItem` with a **public** method `lateFee(days)` that computes the fee.
> - `Book` adds a method `label()` that returns `"<itemId>: <title>"` (allowed because `itemId` is protected).
>
> In `main`, create a book with id `B-101`, title `Clean Code` and a late fee of `2.5` per day. Print its label and the fee for 4 days late (one decimal).

## Expected Output

```text
B-101: Clean Code
Late fee for 4 days: 10.0
```

## Hints

> [!tip]- Hint 1
> The subclass can read the protected `itemId` directly, but must use the public `lateFee` method for the private rate.

> [!tip]- Hint 2
> Pass the id, title and rate up through the subclass constructor to the base constructor (`super(...)` in Java, the member-initialiser list in C++).

## Approach

> [!note]- Approach
> Put each field at the narrowest access level that still lets the code compile: `title` is part of the public interface, `itemId` is needed by subclasses, and the fee rate is an implementation detail hidden behind `lateFee()`.

## Solution

> [!success]- Java
> ```java
> public class Main {
>     static class LibraryItem {
>         public String title;
>         protected String itemId;
>         private double lateFeePerDay;
>
>         LibraryItem(String itemId, String title, double lateFeePerDay) {
>             this.itemId = itemId;
>             this.title = title;
>             this.lateFeePerDay = lateFeePerDay;
>         }
>
>         public double lateFee(int days) { return days * lateFeePerDay; }
>     }
>
>     static class Book extends LibraryItem {
>         Book(String itemId, String title, double rate) { super(itemId, title, rate); }
>
>         String label() { return itemId + ": " + title; }   // protected + public fields
>     }
>
>     public static void main(String[] args) {
>         Book b = new Book("B-101", "Clean Code", 2.5);
>         System.out.println(b.label());
>         System.out.printf("Late fee for 4 days: %.1f%n", b.lateFee(4));
>     }
> }
> ```

> [!success]- C++
> ```cpp
> #include <iomanip>
> #include <iostream>
> #include <string>
>
> class LibraryItem {
> public:
>     std::string title;
>     LibraryItem(std::string id, std::string t, double rate)
>         : title(std::move(t)), itemId(std::move(id)), lateFeePerDay(rate) {}
>     double lateFee(int days) const { return days * lateFeePerDay; }
> protected:
>     std::string itemId;
> private:
>     double lateFeePerDay;
> };
>
> class Book : public LibraryItem {
> public:
>     Book(std::string id, std::string t, double rate) : LibraryItem(std::move(id), std::move(t), rate) {}
>     std::string label() const { return itemId + ": " + title; }   // protected + public members
> };
>
> int main() {
>     Book b("B-101", "Clean Code", 2.5);
>     std::cout << b.label() << "\n";
>     std::cout << std::fixed << std::setprecision(1) << "Late fee for 4 days: " << b.lateFee(4) << "\n";
> }
> ```

---
[[oops-011-access-modifiers|← Prev]] · [[00-oops-index|OOPs]] · [[oops-013-inheritance|Next →]]

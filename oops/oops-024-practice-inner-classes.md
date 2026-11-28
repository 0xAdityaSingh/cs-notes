---
course: OOPs
kind: practice
module: 3
module_name: "Advance OOPS features"
order: 24
title: "Practice (Inner classes)"
difficulty: Core
tags: [oops, oops-module-3, practice]
status: todo
---
# Practice (Inner classes)

<span class="badge core">Core</span> <span class="badge topic">Practice</span> <span class="badge topic">Module 3: Advance OOPS features</span>

> [!abstract] Problem
> Build a `Library` that uses an **inner class** for loans and a **static nested class** for its configuration.
>
> - `Library.Config` (static nested) holds `maxLoans` (set to **2** here).
> - `Library` keeps a list of `Loan` objects. `Loan` is an **inner** class with a `title` and a method `describe()` that returns `"<title> from <library name>"`, reading the outer library's name directly.
> - `Library.borrow(title)` creates a `Loan` if fewer than `maxLoans` are active and returns a message; otherwise it returns `"Limit reached for <title>"`.
> - In `main`, create `Library("City Library", new Library.Config(2))`, borrow `"Dune"`, `"Emma"` and `"Ulysses"`, print each result, then print every loan's `describe()`.

## Expected Output

```text
Borrowed Dune
Borrowed Emma
Limit reached for Ulysses
Dune from City Library
Emma from City Library
```

## Hints

> [!tip]- Hint 1
> `Loan` needs the library's name, so make it a non-static inner class; inside it, `name` (or `Library.this.name`) refers to the outer library.

> [!tip]- Hint 2
> `Config` doesn't need any particular library, so it's a `static` nested class created with `new Library.Config(2)`.

## Approach

> [!note]- Approach
> Use the inner class where the object only makes sense attached to one outer object (a loan belongs to one library) and the static nested class for a helper that stands alone (configuration). In C++ the inner class gets an explicit reference to its library, since C++ nested classes have no implicit outer pointer.

## Solution

> [!success]- Java
> ```java
> import java.util.ArrayList;
> import java.util.List;
>
> class Library {
>     static class Config {
>         final int maxLoans;
>         Config(int maxLoans) { this.maxLoans = maxLoans; }
>     }
>
>     class Loan {
>         private final String title;
>         Loan(String title) { this.title = title; }
>         String describe() { return title + " from " + name; }   // reads the outer library's name
>     }
>
>     private final String name;
>     private final Config config;
>     private final List<Loan> loans = new ArrayList<>();
>
>     Library(String name, Config config) { this.name = name; this.config = config; }
>
>     String borrow(String title) {
>         if (loans.size() >= config.maxLoans) return "Limit reached for " + title;
>         loans.add(new Loan(title));
>         return "Borrowed " + title;
>     }
>
>     List<Loan> loans() { return loans; }
> }
>
> public class Main {
>     public static void main(String[] args) {
>         Library lib = new Library("City Library", new Library.Config(2));
>         for (String t : new String[] { "Dune", "Emma", "Ulysses" })
>             System.out.println(lib.borrow(t));
>         for (Library.Loan l : lib.loans())
>             System.out.println(l.describe());
>     }
> }
> ```

> [!success]- C++
> ```cpp
> #include <iostream>
> #include <string>
> #include <vector>
>
> class Library {
> public:
>     struct Config {
>         int maxLoans;
>         explicit Config(int m) : maxLoans(m) {}
>     };
>
>     class Loan {
>         const Library& lib;                  // explicit link to the outer object
>         std::string title;
>     public:
>         Loan(const Library& l, std::string t) : lib(l), title(std::move(t)) {}
>         std::string describe() const { return title + " from " + lib.name; }
>     };
>
>     Library(std::string n, Config c) : name(std::move(n)), config(c) {}
>
>     std::string borrow(const std::string& title) {
>         if ((int)loans.size() >= config.maxLoans) return "Limit reached for " + title;
>         loans.emplace_back(*this, title);
>         return "Borrowed " + title;
>     }
>
>     const std::vector<Loan>& all() const { return loans; }
>
> private:
>     std::string name;
>     Config config;
>     std::vector<Loan> loans;
> };
>
> int main() {
>     Library lib("City Library", Library::Config(2));
>     for (const char* t : {"Dune", "Emma", "Ulysses"})
>         std::cout << lib.borrow(t) << '\n';
>     for (const auto& l : lib.all())
>         std::cout << l.describe() << '\n';
> }
> ```

---
[[oops-023-inner-classes|← Prev]] · [[00-oops-index|OOPs]] · [[oops-025-association-aggregation-and-composition|Next →]]

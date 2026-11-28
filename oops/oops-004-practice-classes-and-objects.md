---
course: OOPs
kind: practice
module: 1
module_name: "Introduction to OOPS"
order: 4
title: "Practice (Classes and Objects)"
difficulty: Core
tags: [oops, oops-module-1, practice]
status: todo
---
# Practice (Classes and Objects)

<span class="badge core">Core</span> <span class="badge topic">Practice</span> <span class="badge topic">Module 1: Introduction to OOPS</span>

> [!abstract] Problem
> Create a class `Book` with fields `title` (string), `author` (string) and `pages` (int), and a method `describe()` that prints `<title> by <author>, <pages> pages`.
>
> In `main`:
> 1. Create two books: *Clean Code* by *Robert Martin* (464 pages) and *Refactoring* by *Martin Fowler* (448 pages).
> 2. Call `describe()` on both.
> 3. Add 20 pages to the second book (a new edition) and describe it again.
> 4. Print which book has more pages.

## Expected Output

```text
Clean Code by Robert Martin, 464 pages
Refactoring by Martin Fowler, 448 pages
Refactoring by Martin Fowler, 468 pages
Longer: Refactoring
```

## Hints

> [!tip]- Hint 1
> Each object keeps its own `pages`, so changing the second book doesn't affect the first.

> [!tip]- Hint 2
> Compare `b1.pages` and `b2.pages` with a simple `if` and print the title of the bigger one.

## Approach

> [!note]- Approach
> Define the class with three fields and one method. Create two objects, set their fields, and call the method on each. Updating `b2.pages` changes only that object's state. Finally compare the two `pages` values.

## Solution

> [!success]- Java
> ```java
> public class Main {
>     static class Book {
>         String title;
>         String author;
>         int pages;
>
>         void describe() {
>             System.out.println(title + " by " + author + ", " + pages + " pages");
>         }
>     }
>
>     public static void main(String[] args) {
>         Book b1 = new Book();
>         b1.title = "Clean Code";
>         b1.author = "Robert Martin";
>         b1.pages = 464;
>
>         Book b2 = new Book();
>         b2.title = "Refactoring";
>         b2.author = "Martin Fowler";
>         b2.pages = 448;
>
>         b1.describe();
>         b2.describe();
>
>         b2.pages += 20;
>         b2.describe();
>
>         System.out.println("Longer: " + (b1.pages > b2.pages ? b1.title : b2.title));
>     }
> }
> ```

> [!success]- C++
> ```cpp
> #include <iostream>
> #include <string>
>
> class Book {
> public:
>     std::string title;
>     std::string author;
>     int pages = 0;
>
>     void describe() const {
>         std::cout << title << " by " << author << ", " << pages << " pages" << std::endl;
>     }
> };
>
> int main() {
>     Book b1;
>     b1.title = "Clean Code";
>     b1.author = "Robert Martin";
>     b1.pages = 464;
>
>     Book b2;
>     b2.title = "Refactoring";
>     b2.author = "Martin Fowler";
>     b2.pages = 448;
>
>     b1.describe();
>     b2.describe();
>
>     b2.pages += 20;
>     b2.describe();
>
>     std::cout << "Longer: " << (b1.pages > b2.pages ? b1.title : b2.title) << std::endl;
> }
> ```

---
[[oops-003-classes-and-objects|← Prev]] · [[00-oops-index|OOPs]] · [[oops-005-attributes-and-methods|Next →]]

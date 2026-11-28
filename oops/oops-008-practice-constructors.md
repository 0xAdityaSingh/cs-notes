---
course: OOPs
kind: practice
module: 1
module_name: "Introduction to OOPS"
order: 8
title: "Practice (Constructors)"
difficulty: Core
tags: [oops, oops-module-1, practice]
status: todo
---
# Practice (Constructors)

<span class="badge core">Core</span> <span class="badge topic">Practice</span> <span class="badge topic">Module 1: Introduction to OOPS</span>

> [!abstract] Problem
> Create a class `Rectangle` with `width` and `height` (ints) and an `area()` method.
>
> Give it three constructors:
> - a default constructor making a 1 x 1 rectangle,
> - a parameterised constructor `(width, height)`,
> - a square constructor `(side)` that chains to the parameterised one,
>
> plus a **copy** constructor.
>
> In `main`, create a default rectangle, a 4 x 5 rectangle, a square of side 3, and a copy of the 4 x 5 rectangle whose width you then change to 6. Print each rectangle's size and area.

## Expected Output

```text
1x1 area=1
4x5 area=20
3x3 area=9
6x5 area=30
original still 4x5
```

## Hints

> [!tip]- Hint 1
> Write the 2-argument constructor once and make the others call it (`this(...)` in Java, a delegating constructor in C++).

> [!tip]- Hint 2
> Changing the copy's width must not change the original, so the copy needs its own fields.

## Approach

> [!note]- Approach
> The parameterised constructor holds the real initialisation; the default and square constructors delegate to it. The copy constructor copies both fields into a new object, so modifying the copy leaves the original untouched. Java needs the copy constructor written by hand; C++ generates one, but we write it explicitly to mirror the Java version.

## Solution

> [!success]- Java
> ```java
> public class Main {
>     static class Rectangle {
>         int width, height;
>
>         Rectangle() { this(1, 1); }
>         Rectangle(int width, int height) { this.width = width; this.height = height; }
>         Rectangle(int side) { this(side, side); }
>         Rectangle(Rectangle other) { this(other.width, other.height); }
>
>         int area() { return width * height; }
>
>         void print() { System.out.println(width + "x" + height + " area=" + area()); }
>     }
>
>     public static void main(String[] args) {
>         Rectangle a = new Rectangle();
>         Rectangle b = new Rectangle(4, 5);
>         Rectangle c = new Rectangle(3);
>         Rectangle d = new Rectangle(b);
>         d.width = 6;
>
>         a.print();
>         b.print();
>         c.print();
>         d.print();
>         System.out.println("original still " + b.width + "x" + b.height);
>     }
> }
> ```

> [!success]- C++
> ```cpp
> #include <iostream>
>
> class Rectangle {
> public:
>     int width, height;
>
>     Rectangle() : Rectangle(1, 1) {}
>     Rectangle(int width, int height) : width(width), height(height) {}
>     explicit Rectangle(int side) : Rectangle(side, side) {}
>     Rectangle(const Rectangle& other) : Rectangle(other.width, other.height) {}
>
>     int area() const { return width * height; }
>
>     void print() const { std::cout << width << "x" << height << " area=" << area() << std::endl; }
> };
>
> int main() {
>     Rectangle a;
>     Rectangle b(4, 5);
>     Rectangle c(3);
>     Rectangle d(b);
>     d.width = 6;
>
>     a.print();
>     b.print();
>     c.print();
>     d.print();
>     std::cout << "original still " << b.width << "x" << b.height << std::endl;
> }
> ```

---
[[oops-007-constructors|← Prev]] · [[00-oops-index|OOPs]] · [[oops-009-encapsulation|Next →]]

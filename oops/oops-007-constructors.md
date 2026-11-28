---
course: OOPs
kind: lesson
module: 1
module_name: "Introduction to OOPS"
order: 7
title: "Constructors"
difficulty: Basic
tags: [oops, oops-module-1]
status: todo
---
# Constructors

<span class="badge basic">Basic</span> <span class="badge topic">OOPs</span> <span class="badge topic">Module 1: Introduction to OOPS</span>

> [!abstract] Concept
> A **constructor** is a special method that runs when an object is created, putting it into a valid initial state. It has the class's name and no return type. If you write none, the compiler supplies a **default (no-arg) constructor**; as soon as you write any constructor, that free one disappears.

## Key Points

- **Default constructor:** no parameters. **Parameterised constructor:** takes initial values.
- **Constructor overloading:** several constructors with different parameter lists.
- **Constructor chaining:** Java calls another constructor of the same class with `this(...)` (must be the first statement); C++11 uses delegating constructors `Point() : Point(0, 0) {}`.
- **Copy constructor:** C++ generates one automatically (`Point b = a;` copies). Java has none built in; you write `Point(Point other)` yourself or use `clone()`.
- C++ prefers the **member initialiser list** (`: x(x), y(y)`), which initialises instead of assigning; it's required for `const` and reference members.
- Java has **no destructor**; cleanup uses `try-with-resources` / `close()`. C++ has destructors (`~Point()`) that run deterministically when the object dies.

## Example

**Java**
```java
public class Main {
    static class Point {
        int x, y;

        Point() { this(0, 0); }                 // chains to the 2-arg constructor
        Point(int x, int y) { this.x = x; this.y = y; }
        Point(Point other) { this(other.x, other.y); }   // hand-written copy constructor

        public String toString() { return "(" + x + ", " + y + ")"; }
    }

    public static void main(String[] args) {
        Point origin = new Point();
        Point p = new Point(3, 4);
        Point copy = new Point(p);
        copy.x = 10;
        System.out.println(origin + " " + p + " " + copy);   // (0, 0) (3, 4) (10, 4)
    }
}
```

**C++**
```cpp
#include <iostream>

class Point {
public:
    int x, y;
    Point() : Point(0, 0) {}                    // delegating constructor
    Point(int x, int y) : x(x), y(y) {}         // member initialiser list
    // copy constructor is generated automatically
    ~Point() {}                                 // destructor (Java has none)
};

int main() {
    Point origin;
    Point p(3, 4);
    Point copy = p;                             // implicit copy constructor
    copy.x = 10;
    std::cout << "(" << origin.x << ", " << origin.y << ") "
              << "(" << p.x << ", " << p.y << ") "
              << "(" << copy.x << ", " << copy.y << ")" << std::endl;   // (0, 0) (3, 4) (10, 4)
}
```

```mermaid
classDiagram
    class Point {
        +int x
        +int y
        +Point()
        +Point(int x, int y)
        +Point(Point other)
    }
```

## Interview Questions

> [!question]- What happens to the default constructor when you define a parameterised one?
> The compiler stops generating the default no-arg constructor. Code like `new Point()` then fails to compile unless you write a no-arg constructor yourself (in C++ you can also write `Point() = default;`).

> [!question]- Does Java have copy constructors?
> Not built in. Assignment copies only the reference. You can write a constructor that takes another object of the same class and copies its fields, or implement clone(). C++ generates a copy constructor automatically.

> [!question]- What is constructor chaining?
> One constructor calling another of the same class to reuse initialisation logic: `this(...)` as the first statement in Java, or a delegating constructor in the initialiser list in C++11. In inheritance, `super(...)` / base-class initialisers chain to the parent.

---
[[oops-006-practice-attributes-and-methods|← Prev]] · [[00-oops-index|OOPs]] · [[oops-008-practice-constructors|Next →]]

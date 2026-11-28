---
course: OOPs
kind: lesson
module: 3
module_name: "Advance OOPS features"
order: 17
title: "Abstraction"
difficulty: Core
tags: [oops, oops-module-3]
status: todo
---
# Abstraction

<span class="badge core">Core</span> <span class="badge topic">OOPs</span> <span class="badge topic">Module 3: Advance OOPS features</span>

> [!abstract] Concept
> **Abstraction** means exposing **what** an object does while hiding **how** it does it. Callers work against a simple, stable contract (a method name and its meaning) and never depend on the internal details. In Java this is done with **abstract classes** and **interfaces**; in C++ with classes that have **pure virtual functions**.
>
> An **abstract class** can't be instantiated. It can declare abstract methods (no body) that subclasses must implement, and it can also hold fields, constructors and concrete methods shared by all subclasses.

## Key Points

- Java: `abstract class Shape { abstract double area(); }`. C++: `class Shape { public: virtual double area() const = 0; };` (pure virtual).
- An abstract class **can't be instantiated**, but you can hold references or pointers of its type (`Shape s = new Circle(2);`).
- A subclass must implement every abstract method, or be declared abstract itself.
- Abstract classes can have **constructors, fields and concrete methods**, unlike a pure interface.
- In C++, give the base class a **virtual destructor** so deleting through a base pointer destroys the derived object correctly.
- Abstraction (hide complexity behind a contract) is different from encapsulation (hide data and protect invariants), though they work together.

## Example

```mermaid
classDiagram
    class Shape {
        <<abstract>>
        -String name
        +Shape(String name)
        +area()* double
        +describe() String
    }
    class Circle {
        -double r
        +area() double
    }
    class Rectangle {
        -double w
        -double h
        +area() double
    }
    Shape <|-- Circle
    Shape <|-- Rectangle
```

**Java**
```java
abstract class Shape {
    private final String name;

    Shape(String name) { this.name = name; }

    abstract double area();                       // no body: subclasses must implement

    String describe() {                           // concrete method shared by all shapes
        return name + " with area " + String.format("%.2f", area());
    }
}

class Circle extends Shape {
    private final double r;
    Circle(double r) { super("Circle"); this.r = r; }
    @Override double area() { return Math.PI * r * r; }
}

class Rectangle extends Shape {
    private final double w, h;
    Rectangle(double w, double h) { super("Rectangle"); this.w = w; this.h = h; }
    @Override double area() { return w * h; }
}

public class Main {
    public static void main(String[] args) {
        Shape[] shapes = { new Circle(1), new Rectangle(2, 3) };
        for (Shape s : shapes) System.out.println(s.describe());
        // Shape s = new Shape("x");  // compile error: Shape is abstract
    }
}
```

**C++**
```cpp
#include <cmath>
#include <cstdio>
#include <memory>
#include <string>
#include <vector>

class Shape {
    std::string name;
public:
    explicit Shape(std::string n) : name(std::move(n)) {}
    virtual ~Shape() = default;                    // virtual destructor for safe deletion
    virtual double area() const = 0;               // pure virtual: makes Shape abstract
    std::string describe() const {
        char buf[64];
        std::snprintf(buf, sizeof buf, "%.2f", area());
        return name + " with area " + buf;
    }
};

class Circle : public Shape {
    double r;
public:
    explicit Circle(double r) : Shape("Circle"), r(r) {}
    double area() const override { return M_PI * r * r; }
};

class Rectangle : public Shape {
    double w, h;
public:
    Rectangle(double w, double h) : Shape("Rectangle"), w(w), h(h) {}
    double area() const override { return w * h; }
};

int main() {
    std::vector<std::unique_ptr<Shape>> shapes;
    shapes.push_back(std::make_unique<Circle>(1));
    shapes.push_back(std::make_unique<Rectangle>(2, 3));
    for (const auto& s : shapes) std::printf("%s\n", s->describe().c_str());
    // Shape s("x");  // compile error: Shape is abstract
}
```

Both print:
```text
Circle with area 3.14
Rectangle with area 6.00
```

## Interview Questions

> [!question]- What is the difference between abstraction and encapsulation?
> Abstraction hides implementation complexity behind a simple contract (what an object does). Encapsulation bundles data with the methods that use it and restricts direct access to protect invariants (how the data is guarded). Abstraction is a design-level idea; encapsulation is enforced with access modifiers.

> [!question]- Can an abstract class have a constructor? Why would it?
> Yes. It can't be called with `new` directly, but subclass constructors call it (via `super(...)` in Java or the initializer list in C++) to initialise the fields the abstract class owns.

> [!question]- How do you make a class abstract in C++ without the `abstract` keyword?
> Declare at least one pure virtual function, `virtual void f() = 0;`. Any class with an unimplemented pure virtual function can't be instantiated. A pure virtual destructor (with a definition) works when there's no other natural candidate.

---
[[oops-016-practice-polymorphism|← Prev]] · [[00-oops-index|OOPs]] · [[oops-018-practice-abstraction|Next →]]

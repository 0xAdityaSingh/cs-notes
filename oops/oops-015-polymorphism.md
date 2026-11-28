---
course: OOPs
kind: lesson
module: 2
module_name: "Core Principles of OOPS"
order: 15
title: "Polymorphism"
difficulty: Core
tags: [oops, oops-module-2]
status: todo
---
# Polymorphism

<span class="badge core">Core</span> <span class="badge topic">OOPs</span> <span class="badge topic">Module 2: Core Principles of OOPS</span>

> [!abstract] Concept
> **Polymorphism** ("many forms") lets one interface work with objects of different types. **Compile-time** polymorphism is **overloading** (same name, different parameters) and, in C++, templates and operator overloading. **Runtime** polymorphism is **overriding**: a base-class reference calls the subclass's version, chosen by the object's actual type (**dynamic dispatch**).

## Key Points

- **Java:** every non-static, non-private, non-final method is **virtual by default**; `@Override` is an optional but recommended check.
- **C++:** a method is dynamically dispatched only if declared `virtual`; use `override` to catch signature mistakes. Base classes need a `virtual` destructor.
- C++ dispatch needs a **pointer or reference**; passing a derived object **by value** to a base parameter causes **object slicing** (the derived part is cut off).
- Overloading is resolved at compile time from the **static** argument types; overriding at runtime from the **dynamic** object type.
- Static methods are not overridden (Java hides them); neither are fields.
- Implemented with a **vtable** per class and a hidden vptr per object in C++ (the JVM uses similar method tables).

## Example

```mermaid
classDiagram
    Shape <|-- Circle
    Shape <|-- Square
    class Shape {
        +area() double
        +name() String
    }
    class Circle {
        -double r
        +area() double
    }
    class Square {
        -double side
        +area() double
    }
```

**Java**
```java
import java.util.List;

public class Main {
    static abstract class Shape {
        abstract double area();
        String name() { return getClass().getSimpleName(); }
    }
    static class Circle extends Shape {
        private final double r;
        Circle(double r) { this.r = r; }
        @Override double area() { return Math.PI * r * r; }
    }
    static class Square extends Shape {
        private final double side;
        Square(double side) { this.side = side; }
        @Override double area() { return side * side; }
    }

    // compile-time polymorphism: overloading
    static String describe(int x) { return "int " + x; }
    static String describe(double x) { return "double " + x; }

    public static void main(String[] args) {
        List<Shape> shapes = List.of(new Circle(1), new Square(2));
        for (Shape s : shapes)                                   // runtime dispatch
            System.out.printf("%s area = %.2f%n", s.name(), s.area());
        System.out.println(describe(3) + ", " + describe(3.0));
    }
}
```

**C++** (with `virtual`, `override` and object slicing)
```cpp
#include <iostream>
#include <memory>
#include <string>
#include <vector>

struct Shape {
    virtual ~Shape() = default;
    virtual double area() const { return 0; }
    virtual std::string name() const { return "Shape"; }
};
struct Circle : Shape {
    double r;
    explicit Circle(double r) : r(r) {}
    double area() const override { return 3.141592653589793 * r * r; }
    std::string name() const override { return "Circle"; }
};
struct Square : Shape {
    double side;
    explicit Square(double s) : side(s) {}
    double area() const override { return side * side; }
    std::string name() const override { return "Square"; }
};

std::string describe(int x) { return "int " + std::to_string(x); }       // overloading
std::string describe(double) { return "double"; }

void byValue(Shape s) { std::cout << "by value: " << s.name() << "\n"; }  // slicing!
void byRef(const Shape& s) { std::cout << "by ref: " << s.name() << "\n"; }

int main() {
    std::vector<std::unique_ptr<Shape>> shapes;
    shapes.push_back(std::make_unique<Circle>(1));
    shapes.push_back(std::make_unique<Square>(2));
    for (const auto& s : shapes) std::cout << s->name() << " area = " << s->area() << "\n";

    Circle c(1);
    byValue(c);   // prints Shape: the Circle part was sliced off
    byRef(c);     // prints Circle
    std::cout << describe(3) << ", " << describe(3.0) << "\n";
}
```

## Interview Questions

> [!question]- Overloading vs overriding?
> Overloading: same method name with different parameter lists in the same scope, chosen at compile time. Overriding: a subclass provides its own implementation of an inherited method with the same signature, chosen at runtime based on the object's actual type.

> [!question]- Why does C++ need the virtual keyword when Java doesn't?
> C++ defaults to static binding for performance and only uses dynamic dispatch (via the vtable) for methods declared virtual. In Java, instance methods are virtual by default unless they're static, private or final.

> [!question]- What is object slicing?
> In C++, when a derived object is copied into a base-class object (e.g. passed by value), only the base part is copied; the derived data and overrides are lost. Pass by reference or pointer to keep polymorphic behaviour.

---
[[oops-014-practice-inheritance|← Prev]] · [[00-oops-index|OOPs]] · [[oops-016-practice-polymorphism|Next →]]

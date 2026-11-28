---
course: Low-Level Design
module: 2
module_name: "Solid Principles"
order: 4
title: "Open Closed Principle (OCP)"
difficulty: Core
tags: [lld, lld-module-2]
status: todo
---
# Open Closed Principle (OCP)

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 2: Solid Principles</span>

> [!abstract] Concept
> The **Open/Closed Principle (OCP)** says software entities should be **open for extension but closed for modification**. You should be able to add new behaviour (a new shape, payment method, discount type) by **adding new code**, typically a new class implementing an interface, instead of editing existing, tested code.

## Key Points

- Smell: long `if/else` or `switch` chains on a type field that grow with every new case.
- Fix: introduce an abstraction (interface / virtual method) and implement each case as its own class.
- Achieved with **polymorphism**, **Strategy**, **Template Method**, **Decorator**, plugins.
- Existing code isn't touched → less risk of regressions.
- Apply where change is likely; don't pre-abstract everything (YAGNI).

## Example

**Violates OCP:** every new shape means editing `AreaCalculator`.

```cpp
#include <string>

struct Shape { std::string type; double a = 0, b = 0; };

class AreaCalculator {
public:
    double area(const Shape& s) const {
        if (s.type == "circle") return 3.14159 * s.a * s.a;
        if (s.type == "rect")   return s.a * s.b;
        return 0;   // adding "triangle" means modifying this class
    }
};
```

**Follows OCP:** new shapes are new classes; `totalArea` never changes.

```cpp
#include <iostream>
#include <memory>
#include <vector>

class Shape {
public:
    virtual ~Shape() = default;
    virtual double area() const = 0;
};

class Circle : public Shape {
public:
    explicit Circle(double r) : r_(r) {}
    double area() const override { return 3.14159 * r_ * r_; }
private:
    double r_;
};

class Rect : public Shape {
public:
    Rect(double w, double h) : w_(w), h_(h) {}
    double area() const override { return w_ * h_; }
private:
    double w_, h_;
};

double totalArea(const std::vector<std::unique_ptr<Shape>>& shapes) {
    double sum = 0;
    for (const auto& s : shapes) sum += s->area();   // closed for modification
    return sum;
}

int main() {
    std::vector<std::unique_ptr<Shape>> v;
    v.push_back(std::make_unique<Circle>(1));
    v.push_back(std::make_unique<Rect>(2, 3));
    std::cout << totalArea(v) << "\n";               // 9.14159
}
```

```mermaid
classDiagram
    class Shape {
        <<abstract>>
        +area() double
    }
    class Circle {
        -r: double
        +area() double
    }
    class Rect {
        -w: double
        -h: double
        +area() double
    }
    Shape <|-- Circle
    Shape <|-- Rect
```

## Interview Questions

> [!question]- What does open for extension, closed for modification mean?
> You add new behaviour by writing new code (new subclasses or strategies) rather than editing existing, working code, which stays stable.

> [!question]- Which design patterns help achieve OCP?
> Strategy, Template Method, Decorator, Observer, Factory, and plugin architectures, all of which rely on abstractions so new variants plug in without changing callers.

> [!question]- How does a switch on type violate OCP?
> Every new type forces you to find and edit every switch statement that handles types, which risks breaking existing cases and scatters the knowledge of each type across the codebase.

---
[[lld-003-single-responsibility-principle-srp|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-005-liskov-substitution-principle-lsp|Next →]]

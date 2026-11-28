---
course: Low-Level Design
module: 6
module_name: "Behavioural Design Patterns"
order: 30
title: "Visitor Pattern"
difficulty: Core
tags: [lld, lld-module-6]
status: todo
---
# Visitor Pattern

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 6: Behavioural Design Patterns</span>

> [!abstract] Concept
> The **Visitor** pattern lets you **add new operations to a set of classes without modifying those classes**. The operation is moved into a separate **visitor** object with one `visit()` method per element type, and each element implements `accept(visitor)`, which calls back the right `visit` method. This trick is called **double dispatch**.

## Key Points

- Participants: **Visitor** (one `visit(X&)` per element type), **ConcreteVisitors** (one per operation), **Element** (`accept(Visitor&)`), **ConcreteElements**.
- **Double dispatch:** the method run depends on both the element's type and the visitor's type.
- Adding a new **operation** = new visitor class, no element changes (Open/Closed for operations).
- Adding a new **element type** = change every visitor (the trade-off).
- Best when the element hierarchy is **stable** but operations keep growing: compilers' ASTs, document exporters, tax/price calculators.
- Modern C++ alternative: `std::variant` + `std::visit`.

## Example

**Problem:** shapes need many operations (area, export to SVG, collision checks); adding each as a virtual method keeps modifying every shape class.

```mermaid
classDiagram
    class Shape {
        <<interface>>
        +accept(ShapeVisitor)
    }
    class Circle {
        +radius double
        +accept(ShapeVisitor)
    }
    class Rect {
        +w double
        +h double
        +accept(ShapeVisitor)
    }
    class ShapeVisitor {
        <<interface>>
        +visit(Circle)
        +visit(Rect)
    }
    class AreaVisitor
    class SvgExportVisitor
    Shape <|.. Circle
    Shape <|.. Rect
    ShapeVisitor <|.. AreaVisitor
    ShapeVisitor <|.. SvgExportVisitor
    Shape ..> ShapeVisitor : accept calls visit
```

```cpp
#include <iostream>
#include <memory>
#include <vector>
using namespace std;

struct Circle; struct Rect;
struct ShapeVisitor {
    virtual void visit(const Circle&) = 0;
    virtual void visit(const Rect&) = 0;
    virtual ~ShapeVisitor() = default;
};

struct Shape {
    virtual void accept(ShapeVisitor& v) const = 0;
    virtual ~Shape() = default;
};
struct Circle : Shape {
    double r; explicit Circle(double r) : r(r) {}
    void accept(ShapeVisitor& v) const override { v.visit(*this); }   // double dispatch
};
struct Rect : Shape {
    double w, h; Rect(double w, double h) : w(w), h(h) {}
    void accept(ShapeVisitor& v) const override { v.visit(*this); }
};

struct AreaVisitor : ShapeVisitor {
    double total = 0;
    void visit(const Circle& c) override { total += 3.14159 * c.r * c.r; }
    void visit(const Rect& r) override { total += r.w * r.h; }
};
struct SvgExportVisitor : ShapeVisitor {
    void visit(const Circle& c) override { cout << "<circle r='" << c.r << "'/>" << endl; }
    void visit(const Rect& r) override { cout << "<rect width='" << r.w << "' height='" << r.h << "'/>" << endl; }
};

int main() {
    vector<unique_ptr<Shape>> shapes;
    shapes.push_back(make_unique<Circle>(1));
    shapes.push_back(make_unique<Rect>(2, 3));
    AreaVisitor area;
    SvgExportVisitor svg;
    for (auto& s : shapes) { s->accept(area); s->accept(svg); }
    cout << "Total area: " << area.total << endl;
}
```

**When to use:** stable class hierarchy, many unrelated operations over it. **Pitfalls:** adding an element type touches every visitor; visitors may need access to elements' internals (breaks encapsulation).

## Interview Questions

> [!question]- What is double dispatch?
> Selecting the method to run based on the run-time types of two objects. In Visitor, element.accept(visitor) dispatches on the element's type, then visitor.visit(*this) dispatches on the visitor's type, so the right (element, operation) pair runs.

> [!question]- When should you avoid the Visitor pattern?
> When the element hierarchy changes often: every new element type forces a new visit method in every visitor. It suits stable hierarchies with frequently added operations.

> [!question]- What is the modern C++ alternative to Visitor?
> Model the elements as a std::variant<Circle, Rect, ...> and apply operations with std::visit and overloaded lambdas, which gives compile-time checked double dispatch without accept() methods.

---
[[lld-029-chain-of-responsibility|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-031-mediator-pattern|Next →]]

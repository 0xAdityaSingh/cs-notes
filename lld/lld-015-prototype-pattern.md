---
course: Low-Level Design
module: 4
module_name: "Creational Design Patterns"
order: 15
title: "Prototype Pattern"
difficulty: Core
tags: [lld, lld-module-4]
status: todo
---
# Prototype Pattern

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 4: Creational Design Patterns</span>

> [!abstract] Concept
> **Prototype** creates new objects by **cloning an existing instance** (the prototype) instead of constructing them from scratch. Each class implements a `clone()` method, so client code can copy an object **without knowing its concrete type**, which plain copy constructors can't do through a base-class pointer.

## Key Points

- Participants: **Prototype** interface with `clone()`, **ConcretePrototypes** that copy themselves.
- Useful when creation is **expensive** (loaded from disk, computed) and a configured copy is cheaper.
- Lets you copy through a base pointer: `Shape* s = other->clone();` (a **virtual constructor**).
- A **prototype registry** stores pre-configured objects by name; clients clone what they need.
- **Deep vs shallow copy:** objects owning pointers or resources must deep-copy, or clones share state.
- In C++, return `std::unique_ptr<Base>` from `clone()` and implement it with the copy constructor.

## Example

**Problem:** a drawing editor needs to duplicate whatever shape is selected, but it only holds a `Shape*`.

```mermaid
classDiagram
    class Shape {
        <<interface>>
        +clone() Shape
        +describe() string
    }
    class Circle {
        -radius int
        -color string
        +clone() Shape
    }
    class Rectangle {
        -w int
        -h int
        -tags vector
        +clone() Shape
    }
    Shape <|.. Circle
    Shape <|.. Rectangle
    class ShapeRegistry {
        -prototypes map
        +add(name, shape) void
        +create(name) Shape
    }
    ShapeRegistry o-- Shape
```

```cpp
#include <iostream>
#include <map>
#include <memory>
#include <string>
#include <vector>

struct Shape {
    virtual ~Shape() = default;
    virtual std::unique_ptr<Shape> clone() const = 0;  // "virtual constructor"
    virtual std::string describe() const = 0;
};

struct Circle : Shape {
    int radius; std::string color;
    Circle(int r, std::string c) : radius(r), color(std::move(c)) {}
    std::unique_ptr<Shape> clone() const override { return std::make_unique<Circle>(*this); }
    std::string describe() const override { return color + " circle r=" + std::to_string(radius); }
};

struct Rectangle : Shape {
    int w, h; std::vector<std::string> tags;  // vector copies deeply, so clones don't share tags
    Rectangle(int w_, int h_) : w(w_), h(h_) {}
    std::unique_ptr<Shape> clone() const override { return std::make_unique<Rectangle>(*this); }
    std::string describe() const override { return "rect " + std::to_string(w) + "x" + std::to_string(h) + " tags=" + std::to_string(tags.size()); }
};

class ShapeRegistry {
public:
    void add(const std::string& name, std::unique_ptr<Shape> s) { protos_[name] = std::move(s); }
    std::unique_ptr<Shape> create(const std::string& name) const { return protos_.at(name)->clone(); }
private:
    std::map<std::string, std::unique_ptr<Shape>> protos_;
};

int main() {
    ShapeRegistry registry;
    registry.add("red-dot", std::make_unique<Circle>(2, "red"));
    auto base = std::make_unique<Rectangle>(4, 3);
    base->tags = {"ui", "card"};
    registry.add("card", std::move(base));

    auto a = registry.create("card");
    auto b = registry.create("card");
    static_cast<Rectangle&>(*b).tags.push_back("selected");  // only b changes
    std::cout << a->describe() << "\n" << b->describe() << "\n" << registry.create("red-dot")->describe() << "\n";

    const Shape& selected = *a;           // duplicate without knowing the concrete type
    std::cout << "copy: " << selected.clone()->describe() << "\n";
}
```

**When to use:** you need copies of objects known only through an interface, or building from scratch is costly. **Pitfalls:** shallow copies of raw pointers or shared resources, and objects with circular references are hard to clone correctly.

## Interview Questions

> [!question]- What is the Prototype pattern?
> A creational pattern that creates new objects by cloning an existing, pre-configured object through a clone() method, instead of calling a constructor directly.

> [!question]- Why can't you just use the copy constructor?
> Copy constructors aren't virtual: through a Base* you can't call the derived class's copy constructor without knowing the concrete type. A virtual clone() lets each class copy itself correctly.

> [!question]- Shallow vs deep copy in Prototype?
> A shallow copy duplicates pointer values, so the clone shares the pointed-to data with the original; a deep copy duplicates the pointed-to data too. Prototypes owning resources must deep-copy, or changes to one object leak into its clones.

---
[[lld-014-abstract-factory|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-016-adapter-pattern|Next →]]

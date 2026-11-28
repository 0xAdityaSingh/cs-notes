---
course: Low-Level Design
module: 5
module_name: "Structural Design Patterns"
order: 21
title: "Bridge Pattern"
difficulty: Core
tags: [lld, lld-module-5]
status: todo
---
# Bridge Pattern

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 5: Structural Design Patterns</span>

> [!abstract] Concept
> The **Bridge** pattern **separates an abstraction from its implementation** so the two can vary independently. Instead of one inheritance tree that multiplies every abstraction by every implementation (CircleVector, CircleRaster, SquareVector...), the abstraction **holds a reference** to an implementation interface, creating two small hierarchies connected by a "bridge".

## Key Points

- Participants: **Abstraction** (high-level interface, holds an Implementor), **RefinedAbstraction**, **Implementor** (low-level interface), **ConcreteImplementors**.
- Turns m × n subclasses into m + n classes.
- Both sides can be extended without touching the other (Open/Closed Principle).
- The implementation can be chosen or swapped at run time.
- Real examples: GUI toolkits over different OS window systems, a `Notification` abstraction over email/SMS/push senders, JDBC drivers.
- Usually designed up front; Adapter is the after-the-fact fix for incompatible classes.

## Example

**Problem:** shapes (circle, square) must be drawn by different renderers (vector, raster) without a subclass for every pair.

```mermaid
classDiagram
    class Shape {
        <<abstract>>
        #Renderer renderer
        +draw()
    }
    class Circle
    class Square
    class Renderer {
        <<interface>>
        +renderCircle(double radius)
        +renderSquare(double side)
    }
    class VectorRenderer
    class RasterRenderer
    Shape <|-- Circle
    Shape <|-- Square
    Renderer <|.. VectorRenderer
    Renderer <|.. RasterRenderer
    Shape o--> Renderer : bridge
```

```cpp
#include <iostream>
#include <memory>

// Implementor hierarchy
class Renderer {
public:
    virtual void renderCircle(double radius) = 0;
    virtual void renderSquare(double side) = 0;
    virtual ~Renderer() = default;
};

class VectorRenderer : public Renderer {
public:
    void renderCircle(double r) override { std::cout << "Vector circle r=" << r << std::endl; }
    void renderSquare(double s) override { std::cout << "Vector square s=" << s << std::endl; }
};

class RasterRenderer : public Renderer {
public:
    void renderCircle(double r) override { std::cout << "Pixel circle r=" << r << std::endl; }
    void renderSquare(double s) override { std::cout << "Pixel square s=" << s << std::endl; }
};

// Abstraction hierarchy, holding a renderer (the bridge)
class Shape {
protected:
    std::shared_ptr<Renderer> renderer;
public:
    explicit Shape(std::shared_ptr<Renderer> r) : renderer(std::move(r)) {}
    virtual void draw() = 0;
    virtual ~Shape() = default;
};

class Circle : public Shape {
    double radius;
public:
    Circle(std::shared_ptr<Renderer> r, double rad) : Shape(std::move(r)), radius(rad) {}
    void draw() override { renderer->renderCircle(radius); }
};

class Square : public Shape {
    double side;
public:
    Square(std::shared_ptr<Renderer> r, double s) : Shape(std::move(r)), side(s) {}
    void draw() override { renderer->renderSquare(side); }
};

int main() {
    auto vector = std::make_shared<VectorRenderer>();
    auto raster = std::make_shared<RasterRenderer>();
    Circle(vector, 5).draw();
    Circle(raster, 5).draw();
    Square(raster, 3).draw();
}
```

**When to use:** a class varies along two independent dimensions (what it is, and how it's carried out), or the implementation must be switchable at run time.
**Pitfalls:** adds indirection and more classes for problems that only have one dimension; the implementor interface must be general enough for every abstraction.

## Interview Questions

> [!question]- What problem does the Bridge pattern solve?
> Class explosion when a concept varies in two independent dimensions. Bridge splits them into an abstraction hierarchy and an implementation hierarchy connected by composition, so m abstractions and n implementations need m + n classes instead of m × n.

> [!question]- Bridge vs Strategy?
> They look alike (an object holding an interface it delegates to). Strategy swaps one algorithm inside a single class, and the context usually has no hierarchy of its own. Bridge is structural: it separates a whole abstraction hierarchy from an implementation hierarchy so both can grow independently.

> [!question]- Bridge vs Adapter?
> Bridge is designed up front to let abstraction and implementation evolve separately. Adapter is applied after the fact to make an existing incompatible class fit an interface the client already expects.

---
[[lld-020-proxy-pattern|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-022-flyweight-pattern|Next →]]

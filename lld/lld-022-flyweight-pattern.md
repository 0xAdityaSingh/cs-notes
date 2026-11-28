---
course: Low-Level Design
module: 5
module_name: "Structural Design Patterns"
order: 22
title: "Flyweight Pattern"
difficulty: Core
tags: [lld, lld-module-5]
status: todo
---
# Flyweight Pattern

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 5: Structural Design Patterns</span>

> [!abstract] Concept
> The **Flyweight** pattern saves memory when you need **huge numbers of similar objects**. It splits object state into **intrinsic** state (shared, immutable, the same for many objects) and **extrinsic** state (unique per object, passed in or stored outside). A **factory** caches and reuses the shared flyweights.

## Key Points

- **Intrinsic state:** shared and immutable (a tree species' texture, a glyph's font data).
- **Extrinsic state:** context-specific, kept by the client (each tree's x, y position).
- **Flyweight factory:** returns an existing flyweight for a key or creates one once.
- Flyweights must be **immutable**, since many objects share them.
- Real examples: character glyphs in text editors, game particles and trees, Java's `Integer` cache and string interning.
- Worth it only when object count is huge and most state is shareable.

## Example

**Problem:** a game forest has 100,000 trees but only a few species; storing the texture and colour in every tree wastes memory.

```mermaid
classDiagram
    class TreeType {
        -string name
        -string color
        -string texture
        +draw(int x, int y)
    }
    class TreeFactory {
        -map types
        +get(string name, string color, string texture) TreeType
    }
    class Tree {
        -int x
        -int y
        -TreeType type
        +draw()
    }
    TreeFactory --> TreeType : caches
    Tree --> TreeType : shares
    Forest o--> Tree
```

```cpp
#include <iostream>
#include <memory>
#include <string>
#include <unordered_map>
#include <vector>

// Flyweight: intrinsic, shared, immutable state
class TreeType {
    std::string name, color, texture;
public:
    TreeType(std::string n, std::string c, std::string t)
        : name(std::move(n)), color(std::move(c)), texture(std::move(t)) {}
    void draw(int x, int y) const {
        std::cout << name << " at (" << x << "," << y << ")" << std::endl;
    }
};

class TreeFactory {
    std::unordered_map<std::string, std::shared_ptr<TreeType>> types;
public:
    std::shared_ptr<TreeType> get(const std::string& name, const std::string& color, const std::string& texture) {
        std::string key = name + "|" + color + "|" + texture;
        auto it = types.find(key);
        if (it != types.end()) return it->second;          // reuse
        auto type = std::make_shared<TreeType>(name, color, texture);
        types[key] = type;
        return type;
    }
    size_t count() const { return types.size(); }
};

// Context: extrinsic state (position) + pointer to the shared flyweight
struct Tree {
    int x, y;
    std::shared_ptr<TreeType> type;
    void draw() const { type->draw(x, y); }
};

int main() {
    TreeFactory factory;
    std::vector<Tree> forest;
    for (int i = 0; i < 100000; i++) {
        bool oak = i % 2 == 0;
        forest.push_back({i % 500, i / 500,
                          oak ? factory.get("Oak", "green", "oak.png")
                              : factory.get("Pine", "dark green", "pine.png")});
    }
    forest[0].draw();
    forest[1].draw();
    std::cout << forest.size() << " trees share " << factory.count() << " tree types" << std::endl;
}
```

**When to use:** an application creates a very large number of objects whose state is mostly shared and can be made immutable.
**Pitfalls:** extra complexity and lookup cost; extrinsic state must be passed around correctly; any mutation of a shared flyweight affects every user.

## Interview Questions

> [!question]- What are intrinsic and extrinsic state in the Flyweight pattern?
> Intrinsic state is shared, context-independent and immutable, so it lives inside the flyweight (e.g. a font glyph's shape). Extrinsic state depends on context and differs per use, so the client stores it and passes it in (e.g. the glyph's position on the page).

> [!question]- Why must flyweights be immutable?
> The same flyweight instance is shared by many contexts. If one user changed it, every other user would see the change unexpectedly.

> [!question]- Give real-world uses of Flyweight.
> Character glyphs in word processors, trees, bullets and particles in games, string interning, Java's Integer.valueOf cache for small values, and icon caches in UIs.

---
[[lld-021-bridge-pattern|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-023-iterator-pattern|Next →]]

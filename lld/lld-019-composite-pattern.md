---
course: Low-Level Design
module: 5
module_name: "Structural Design Patterns"
order: 19
title: "Composite Pattern"
difficulty: Core
tags: [lld, lld-module-5]
status: todo
---
# Composite Pattern

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 5: Structural Design Patterns</span>

> [!abstract] Concept
> The **Composite** pattern lets you treat **individual objects and groups of objects the same way** by arranging them in a **tree**. Leaves and composites share one interface, and a composite forwards operations to its children, so client code doesn't need to care whether it holds one item or a whole hierarchy.

## Key Points

- Participants: **Component** (common interface), **Leaf** (no children), **Composite** (holds child Components).
- Operations recurse naturally: a folder's size = sum of its children's sizes.
- Clients treat a single file and a whole folder uniformly.
- Real examples: file systems, UI widget trees, organisation charts, menus with submenus, expression trees.
- Design choice: put `add/remove` only on Composite (type-safe) or on Component (uniform but leaves must reject them).
- Watch for cycles (a folder containing itself) and very deep recursion.

## Example

**Problem:** compute the size of a file or a folder full of nested files and folders, with the same call.

```mermaid
classDiagram
    class FileSystemItem {
        <<interface>>
        +size() long
        +print(int indent)
    }
    class File {
        -string name
        -long bytes
    }
    class Folder {
        -string name
        -vector children
        +add(FileSystemItem item)
    }
    FileSystemItem <|.. File
    FileSystemItem <|.. Folder
    Folder o--> FileSystemItem : children
```

```cpp
#include <iostream>
#include <memory>
#include <string>
#include <vector>

class FileSystemItem {
public:
    virtual long size() const = 0;
    virtual void print(int indent = 0) const = 0;
    virtual ~FileSystemItem() = default;
};

class File : public FileSystemItem {
    std::string name;
    long bytes;
public:
    File(std::string n, long b) : name(std::move(n)), bytes(b) {}
    long size() const override { return bytes; }
    void print(int indent) const override {
        std::cout << std::string(indent, ' ') << name << " (" << bytes << " B)" << std::endl;
    }
};

class Folder : public FileSystemItem {
    std::string name;
    std::vector<std::unique_ptr<FileSystemItem>> children;
public:
    explicit Folder(std::string n) : name(std::move(n)) {}
    void add(std::unique_ptr<FileSystemItem> item) { children.push_back(std::move(item)); }
    long size() const override {
        long total = 0;
        for (const auto& c : children) total += c->size();   // recurse into the tree
        return total;
    }
    void print(int indent) const override {
        std::cout << std::string(indent, ' ') << name << "/ (" << size() << " B)" << std::endl;
        for (const auto& c : children) c->print(indent + 2);
    }
};

int main() {
    auto photos = std::make_unique<Folder>("photos");
    photos->add(std::make_unique<File>("beach.jpg", 2000));
    photos->add(std::make_unique<File>("hike.jpg", 3000));

    Folder root("home");
    root.add(std::make_unique<File>("notes.txt", 500));
    root.add(std::move(photos));

    root.print(0);                       // home/ (5500 B) ...
    std::cout << "Total: " << root.size() << " B" << std::endl;
}
```

**When to use:** data that is naturally a part-whole hierarchy, where clients should treat one item and a group the same way.
**Pitfalls:** a uniform interface can make it too easy to call child operations on leaves; very general components make it hard to restrict which children a composite may hold.

## Interview Questions

> [!question]- What problem does the Composite pattern solve?
> It lets clients treat individual objects and compositions of objects uniformly, by giving leaves and containers the same interface and arranging them in a tree.

> [!question]- Where should add() and remove() live in a Composite design?
> Either on the Composite only, which is type-safe but means clients must know whether they hold a composite, or on the Component interface, which is uniform but forces leaves to reject or ignore those calls. Most modern designs keep them on the Composite.

> [!question]- Give real-world examples of the Composite pattern.
> File systems (files and folders), GUI component trees (panels containing buttons and other panels), organisation hierarchies, nested menus, and abstract syntax trees.

---
[[lld-018-facade-pattern|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-020-proxy-pattern|Next →]]

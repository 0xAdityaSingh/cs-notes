---
course: Low-Level Design
module: 5
module_name: "Structural Design Patterns"
order: 20
title: "Proxy Pattern"
difficulty: Core
tags: [lld, lld-module-5]
status: todo
---
# Proxy Pattern

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 5: Structural Design Patterns</span>

> [!abstract] Concept
> The **Proxy** pattern provides a **stand-in object** with the **same interface** as the real object and **controls access** to it. The proxy decides when and whether to forward calls, which enables lazy loading, access checks, caching, logging or calling an object that lives on another machine.

## Key Points

- Participants: **Subject** (interface), **RealSubject** (does the real work), **Proxy** (implements Subject, holds or creates the RealSubject).
- **Virtual proxy:** creates an expensive object only when first needed (lazy loading).
- **Protection proxy:** checks permissions before forwarding.
- **Caching proxy:** returns stored results for repeated requests.
- **Remote proxy:** represents an object in another process or machine (RPC stubs, gRPC clients).
- Real examples: ORM lazy-loaded relations, CDN/reverse proxies, `std::shared_ptr` as a smart reference.

## Example

**Problem:** loading a high-resolution image from disk is slow, and many images may never be shown.

```mermaid
classDiagram
    class Image {
        <<interface>>
        +display()
    }
    class RealImage {
        -string file
        +display()
    }
    class ImageProxy {
        -string file
        -RealImage real
        +display()
    }
    Image <|.. RealImage
    Image <|.. ImageProxy
    ImageProxy --> RealImage : creates on first use
```

```cpp
#include <iostream>
#include <memory>
#include <string>

class Image {
public:
    virtual void display() = 0;
    virtual ~Image() = default;
};

class RealImage : public Image {
    std::string file;
public:
    explicit RealImage(std::string f) : file(std::move(f)) {
        std::cout << "Loading " << file << " from disk" << std::endl;   // expensive
    }
    void display() override { std::cout << "Showing " << file << std::endl; }
};

// Virtual proxy: same interface, creates the real image only when needed
class ImageProxy : public Image {
    std::string file;
    std::unique_ptr<RealImage> real;
public:
    explicit ImageProxy(std::string f) : file(std::move(f)) {}
    void display() override {
        if (!real) real = std::make_unique<RealImage>(file);
        real->display();
    }
};

int main() {
    ImageProxy photo("mountain.png");     // nothing loaded yet
    std::cout << "Gallery opened" << std::endl;
    photo.display();                      // loads, then shows
    photo.display();                      // shows from memory
}
```

**When to use:** you need control around access to an object: lazy creation, security checks, caching, logging, or hiding that it's remote.
**Pitfalls:** extra indirection and latency; a lazy proxy can make the first call unexpectedly slow; keep the proxy's interface identical to the real subject.

## Interview Questions

> [!question]- What are the common types of proxy?
> Virtual proxy (lazy creation of expensive objects), protection proxy (access control), caching proxy (reuse results), remote proxy (local representative of a remote object), and smart reference (extra bookkeeping like reference counting).

> [!question]- Proxy vs Decorator?
> Both wrap an object and keep its interface. A decorator adds behaviour and is typically composed and stacked by the client. A proxy controls access to the real object and usually creates or manages it itself; the client often doesn't know a proxy is involved.

> [!question]- Proxy vs Facade vs Adapter?
> Proxy keeps the same interface and controls access to one object. Facade offers a new simplified interface to many objects. Adapter converts one object's interface into a different one the client expects.

---
[[lld-019-composite-pattern|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-021-bridge-pattern|Next →]]

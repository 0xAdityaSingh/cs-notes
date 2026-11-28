---
course: OOPs
kind: lesson
module: 6
module_name: "OOP Design and Lifecycle Management"
order: 33
title: "Object Lifecycle"
difficulty: Core
tags: [oops, oops-module-6]
status: todo
---
# Object Lifecycle

<span class="badge core">Core</span> <span class="badge topic">OOPs</span> <span class="badge topic">Module 6: OOP Design and Lifecycle Management</span>

> [!abstract] Concept
> Every object goes through a **lifecycle**: it is **created** (memory allocated, constructor runs), **used**, and eventually **destroyed** (its memory reclaimed and any resources it holds released).
>
> The big difference between the two languages is **who decides when destruction happens**. In Java, objects live on the heap and the **garbage collector** reclaims them at some point after they become unreachable, so you can't rely on timing. In C++, the programmer controls it: local objects are destroyed **deterministically** at the end of their scope, which is what makes RAII possible.

## Key Points

- **Creation (Java):** class loading and static initialisers run once; then `new` allocates memory, fields get defaults, the constructor chain runs (superclass first), and a reference is returned.
- **Reachability:** an object stays alive while any chain of references from a GC root (stack variables, static fields) reaches it.
- **Garbage collection:** unreachable objects are reclaimed automatically; generational collectors (young/old generations) make this cheap for short-lived objects.
- **finalize() is deprecated** (unpredictable, slow, may never run). For non-memory resources use **try-with-resources** (`AutoCloseable`) or `java.lang.ref.Cleaner` as a safety net.
- **C++:** stack objects die at scope end; heap objects die on `delete`, or automatically via `std::unique_ptr` / `std::shared_ptr`. Destructors run in **reverse order of construction**.
- Leaks still happen in Java: an object referenced from a long-lived collection or static field is never unreachable.

## Example

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Created: new / constructor
    Created --> InUse: referenced
    InUse --> Unreachable: last reference dropped
    Unreachable --> Collected: GC reclaims memory (Java)
    InUse --> Destroyed: scope ends / delete (C++ destructor)
    Collected --> [*]
    Destroyed --> [*]
```

Deterministic cleanup in both languages: try-with-resources in Java, destructors in C++.

**Java**

```java
class Resource implements AutoCloseable {
    private final String name;

    Resource(String name) {
        this.name = name;
        System.out.println("open " + name);
    }

    @Override
    public void close() { System.out.println("close " + name); }
}

public class Main {
    public static void main(String[] args) {
        try (Resource a = new Resource("A"); Resource b = new Resource("B")) {
            System.out.println("using A and B");
        }   // closed in reverse order: B, then A
    }
}
```

**C++**

```cpp
#include <iostream>
#include <string>
#include <utility>

class Resource {
    std::string name;
public:
    explicit Resource(std::string n) : name(std::move(n)) { std::cout << "open " << name << "\n"; }
    ~Resource() { std::cout << "close " << name << "\n"; }
    Resource(const Resource&) = delete;              // one owner per resource
    Resource& operator=(const Resource&) = delete;
};

int main() {
    {
        Resource a("A");
        Resource b("B");
        std::cout << "using A and B\n";
    }   // destructors run in reverse order of construction: B, then A
}
```

Output (both):
```text
open A
open B
using A and B
close B
close A
```

## Interview Questions

> [!question]- When is a Java object eligible for garbage collection?
> When it's no longer reachable from any GC root (live thread stacks, static fields, JNI references). Setting a reference to null only helps if that was the last path to the object; the GC then reclaims it at a time of its own choosing.

> [!question]- Why is finalize() deprecated?
> There's no guarantee when, or even whether, it runs; it slows down allocation and collection; it can resurrect objects; and exceptions in it are ignored. Deterministic cleanup belongs in `close()` with try-with-resources, with `Cleaner` as an optional safety net.

> [!question]- Destructor vs garbage collection?
> A C++ destructor runs at a known moment (end of scope or `delete`) and releases any resource, which enables RAII. Java's garbage collector only reclaims memory, at an unpredictable time, so other resources (files, sockets, locks) must be released explicitly.

---
[[oops-032-design-principles|← Prev]] · [[00-oops-index|OOPs]]

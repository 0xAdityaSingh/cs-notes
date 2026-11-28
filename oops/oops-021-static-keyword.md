---
course: OOPs
kind: lesson
module: 3
module_name: "Advance OOPS features"
order: 21
title: "Static Keyword"
difficulty: Core
tags: [oops, oops-module-3]
status: todo
---
# Static Keyword

<span class="badge core">Core</span> <span class="badge topic">OOPs</span> <span class="badge topic">Module 3: Advance OOPS features</span>

> [!abstract] Concept
> `static` members belong to the **class itself**, not to any one object. A static field has **one copy shared by all instances**; a static method can be called without creating an object (`Math.max(...)`) and has no `this`, so it can't touch instance fields directly.
>
> Java also has **static initializer blocks** (run once when the class is loaded) and **static nested classes**. C++ has static data members (defined once, or `inline static` since C++17), static member functions, and `static` local variables that keep their value between calls.

## Key Points

- **Static field:** one shared copy per class, e.g. a counter of objects created or a shared configuration constant.
- **Static method:** called as `ClassName.method()`; no `this`, so it can only use static members directly (or objects passed in).
- **Static block** (Java): `static { ... }` runs once when the class is first loaded; used to initialise complex static data.
- **Static nested class** (Java): doesn't hold a reference to an outer instance (see Inner classes).
- `static final` = a class-level constant (`static final int MAX = 10;`). C++: `static constexpr int MAX = 10;`.
- C++: declare `static int count;` in the class and define it once outside (`int Counter::count = 0;`), or use `inline static int count = 0;` (C++17).
- Static state is effectively global: easy to share, but it makes testing harder and needs synchronisation across threads.

## Example

```mermaid
classDiagram
    class Ticket {
        -int nextId$
        -int id
        +Ticket()
        +issued()$ int
        +getId() int
    }
```
Underlined members (`$`) are static: one copy for the whole class.

**Java**
```java
class Ticket {
    private static int nextId;            // shared by every Ticket
    static final String PREFIX = "TKT-";  // class constant
    private final int id;

    static {                              // runs once when Ticket is loaded
        nextId = 1000;
    }

    Ticket() { id = nextId++; }

    static int issued() { return nextId - 1000; }   // no object needed
    String code() { return PREFIX + id; }
}

public class Main {
    public static void main(String[] args) {
        Ticket a = new Ticket(), b = new Ticket(), c = new Ticket();
        System.out.println(a.code() + " " + b.code() + " " + c.code());
        System.out.println("Issued: " + Ticket.issued());
    }
}
```

**C++**
```cpp
#include <iostream>
#include <string>

class Ticket {
    inline static int nextId = 1000;      // C++17: defined in the class, shared by all
    int id;
public:
    static constexpr const char* PREFIX = "TKT-";
    Ticket() : id(nextId++) {}
    static int issued() { return nextId - 1000; }
    std::string code() const { return PREFIX + std::to_string(id); }
};

int main() {
    Ticket a, b, c;
    std::cout << a.code() << ' ' << b.code() << ' ' << c.code() << '\n';
    std::cout << "Issued: " << Ticket::issued() << '\n';
}
```

Both print:
```text
TKT-1000 TKT-1001 TKT-1002
Issued: 3
```

## Interview Questions

> [!question]- Why can't a static method access instance variables directly?
> A static method runs without any object, so there is no `this` to say whose instance variables to read. It can only use static members, its parameters, or objects it creates or receives.

> [!question]- When does a Java static block run?
> Once, when the class is first loaded and initialised by the JVM (on first use, such as creating an instance or touching a static member), before any constructor runs. Multiple static blocks run in the order they appear.

> [!question]- Can a static method be overridden?
> No. Static methods are resolved at compile time by the declared type, so a subclass method with the same signature **hides** the parent's rather than overriding it; there's no runtime polymorphism. In C++ a static member function can't be virtual.

---
[[oops-020-practice-interfaces|← Prev]] · [[00-oops-index|OOPs]] · [[oops-022-practice-static-keyword|Next →]]

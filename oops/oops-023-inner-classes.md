---
course: OOPs
kind: lesson
module: 3
module_name: "Advance OOPS features"
order: 23
title: "Inner classes"
difficulty: Core
tags: [oops, oops-module-3]
status: todo
---
# Inner classes

<span class="badge core">Core</span> <span class="badge topic">OOPs</span> <span class="badge topic">Module 3: Advance OOPS features</span>

> [!abstract] Concept
> Java lets you define a class **inside** another class. There are four kinds:
>
> - **Inner (non-static member) class:** every instance is tied to an instance of the outer class and can read its fields, even private ones. Created with `outer.new Inner()`.
> - **Static nested class:** no link to an outer instance; it's just a class namespaced inside another (`Outer.Nested`). Created with `new Outer.Nested()`.
> - **Local class:** declared inside a method; can use the method's **effectively final** local variables.
> - **Anonymous class:** a one-off unnamed subclass or interface implementation, written inline. Since Java 8, a **lambda** replaces most anonymous classes for functional interfaces.
>
> C++ nested classes behave like Java's **static nested** classes: they have access to the outer class's private members but **no implicit outer object**, so you pass one in explicitly. C++ lambdas cover local and anonymous classes, capturing variables by value or reference.

## Key Points

- Inner class instances hold a hidden reference `Outer.this`; that can keep the outer object alive (a memory-leak risk, e.g. in listeners).
- Prefer **static nested** classes unless you really need the outer instance (Effective Java item 24).
- Builders are usually static nested classes: `new Pizza.Builder().size(12).build()`.
- Local and anonymous classes and lambdas can only capture **effectively final** locals in Java.
- Inside an inner class, `this` is the inner object and `Outer.this` is the enclosing one.
- C++: a nested class is a member, so it can access the enclosing class's private members, but it needs an explicit pointer or reference to an outer object.
- C++ lambdas capture explicitly: `[x]` by value, `[&x]` by reference, `[this]` for members.

## Example

```mermaid
classDiagram
    class Playlist {
        -List~String~ songs
        +add(String)
        +iterator() Cursor
    }
    class Cursor {
        <<inner>>
        -int pos
        +hasNext() bool
        +next() String
    }
    class Stats {
        <<static nested>>
        +longest(List~String~) String
    }
    Playlist *-- Cursor
    Playlist .. Stats
```

**Java**
```java
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

class Playlist {
    private final List<String> songs = new ArrayList<>();

    void add(String s) { songs.add(s); }

    class Cursor {                                    // inner: sees Playlist.this.songs
        private int pos = 0;
        boolean hasNext() { return pos < songs.size(); }
        String next() { return songs.get(pos++); }
    }

    static class Stats {                              // static nested: no outer instance
        static String longest(List<String> list) {
            return list.stream().max(Comparator.comparingInt(String::length)).orElse("");
        }
    }

    Cursor cursor() { return new Cursor(); }
    List<String> songs() { return songs; }
}

public class Main {
    public static void main(String[] args) {
        Playlist p = new Playlist();
        p.add("Yellow");
        p.add("Clocks");
        p.add("Fix You");

        Playlist.Cursor c = p.cursor();               // or: p.new Cursor()
        while (c.hasNext()) System.out.println("Playing " + c.next());

        System.out.println("Longest: " + Playlist.Stats.longest(p.songs()));

        int limit = 6;                                // effectively final
        Runnable report = () -> System.out.println("Titles over " + limit + " chars: "
                + p.songs().stream().filter(s -> s.length() > limit).count());
        report.run();
    }
}
```

**C++**
```cpp
#include <algorithm>
#include <functional>
#include <iostream>
#include <string>
#include <vector>

class Playlist {
    std::vector<std::string> songs;
public:
    void add(const std::string& s) { songs.push_back(s); }

    class Cursor {                                    // nested: no implicit outer object
        const Playlist& owner;                        // so it is passed in explicitly
        size_t pos = 0;
    public:
        explicit Cursor(const Playlist& p) : owner(p) {}
        bool hasNext() const { return pos < owner.songs.size(); }   // may read private songs
        std::string next() { return owner.songs[pos++]; }
    };

    struct Stats {
        static std::string longest(const std::vector<std::string>& list) {
            auto it = std::max_element(list.begin(), list.end(),
                [](const std::string& a, const std::string& b) { return a.size() < b.size(); });
            return it == list.end() ? "" : *it;
        }
    };

    Cursor cursor() const { return Cursor(*this); }
    const std::vector<std::string>& all() const { return songs; }
};

int main() {
    Playlist p;
    p.add("Yellow");
    p.add("Clocks");
    p.add("Fix You");

    Playlist::Cursor c = p.cursor();
    while (c.hasNext()) std::cout << "Playing " << c.next() << '\n';

    std::cout << "Longest: " << Playlist::Stats::longest(p.all()) << '\n';

    size_t limit = 6;
    std::function<void()> report = [&p, limit] {      // captures replace anonymous classes
        auto n = std::count_if(p.all().begin(), p.all().end(),
                               [limit](const std::string& s) { return s.size() > limit; });
        std::cout << "Titles over " << limit << " chars: " << n << '\n';
    };
    report();
}
```

Both print:
```text
Playing Yellow
Playing Clocks
Playing Fix You
Longest: Fix You
Titles over 6 chars: 1
```

## Interview Questions

> [!question]- Inner class vs static nested class in Java?
> An inner class instance is bound to an instance of the outer class (it holds a hidden `Outer.this` reference) and can access its instance members; it's created with `outer.new Inner()`. A static nested class has no outer instance, can only access the outer class's static members directly, and is created with `new Outer.Nested()`.

> [!question]- Why must local variables captured by a lambda or anonymous class be effectively final?
> The lambda gets a copy of the value, not the variable itself, and may run after the method returns. If the variable could change, the copy and the original could disagree, so Java forbids reassigning captured locals.

> [!question]- How is a C++ nested class different from a Java inner class?
> A C++ nested class is like Java's static nested class: it can access the enclosing class's private members but has no implicit pointer to an enclosing object. To work with an outer instance it must be given a pointer or reference explicitly.

---
[[oops-022-practice-static-keyword|← Prev]] · [[00-oops-index|OOPs]] · [[oops-024-practice-inner-classes|Next →]]

---
course: OOPs
kind: lesson
module: 2
module_name: "Core Principles of OOPS"
order: 13
title: "Inheritance"
difficulty: Core
tags: [oops, oops-module-2]
status: todo
---
# Inheritance

<span class="badge core">Core</span> <span class="badge topic">OOPs</span> <span class="badge topic">Module 2: Core Principles of OOPS</span>

> [!abstract] Concept
> **Inheritance** lets a class (**subclass / derived class**) acquire the fields and methods of another (**superclass / base class**) and extend or specialise them. It models an **"is-a"** relationship and enables code reuse and polymorphism. Java allows **single class inheritance** (plus many interfaces); C++ allows **multiple inheritance**, which brings the **diamond problem**, solved with `virtual` inheritance.

## Key Points

- Java: `class Dog extends Animal`; call the parent with `super(...)` / `super.method()`.
- C++: `class Dog : public Animal`; call the parent with `Animal(...)` in the initialiser list or `Animal::method()`.
- Types: single, multilevel, hierarchical; **multiple** only via interfaces in Java, directly in C++.
- **Diamond problem:** `D` inherits `B` and `C`, both inheriting `A` → two copies of `A`. C++ fixes it with `virtual` base classes; Java avoids it (interfaces with default methods must resolve conflicts explicitly).
- Constructors run **base first**, then derived; destructors (C++) run in reverse.
- Prefer **composition** when the relationship is really "has-a"; deep inheritance trees are brittle.
- Java `final class` and C++ `final` prevent further inheritance.

## Example

```mermaid
classDiagram
    Animal <|-- Dog
    Animal <|-- Cat
    class Animal {
        #String name
        +Animal(String name)
        +describe() String
    }
    class Dog {
        +fetch() String
    }
    class Cat {
        +describe() String
    }
```

**Java**
```java
public class Main {
    static class Animal {
        protected String name;
        Animal(String name) { this.name = name; System.out.println("Animal ctor: " + name); }
        String describe() { return name + " is an animal"; }
    }

    static class Dog extends Animal {
        Dog(String name) { super(name); System.out.println("Dog ctor"); }   // base runs first
        String fetch() { return name + " fetches the ball"; }
    }

    static class Cat extends Animal {
        Cat(String name) { super(name); }
        @Override String describe() { return super.describe() + " and ignores you"; }
    }

    public static void main(String[] args) {
        Dog d = new Dog("Rex");
        System.out.println(d.describe());
        System.out.println(d.fetch());
        System.out.println(new Cat("Tom").describe());
    }
}
```

**C++** (including the diamond problem and `virtual` inheritance)
```cpp
#include <iostream>
#include <string>

class Animal {
protected:
    std::string name;
public:
    explicit Animal(std::string n) : name(std::move(n)) { std::cout << "Animal ctor: " << name << "\n"; }
    virtual ~Animal() = default;
    virtual std::string describe() const { return name + " is an animal"; }
};

class Dog : public Animal {
public:
    explicit Dog(std::string n) : Animal(std::move(n)) { std::cout << "Dog ctor\n"; }  // base runs first
    std::string fetch() const { return name + " fetches the ball"; }
};

class Cat : public Animal {
public:
    explicit Cat(std::string n) : Animal(std::move(n)) {}
    std::string describe() const override { return Animal::describe() + " and ignores you"; }
};

// Diamond: without `virtual`, Amphibian would contain two Vehicle sub-objects.
struct Vehicle { int wheels = 0; };
struct Car : virtual Vehicle {};
struct Boat : virtual Vehicle {};
struct Amphibian : Car, Boat {};

int main() {
    Dog d("Rex");
    std::cout << d.describe() << "\n" << d.fetch() << "\n" << Cat("Tom").describe() << "\n";
    Amphibian a;
    a.wheels = 4;                         // unambiguous: one shared Vehicle
    std::cout << "wheels = " << a.wheels << "\n";
}
```

## Interview Questions

> [!question]- Why doesn't Java support multiple class inheritance?
> To avoid the diamond problem and its ambiguity about which inherited implementation and state to use. Java allows multiple inheritance of type through interfaces instead; if two default methods clash, the class must override and choose explicitly.

> [!question]- What is the diamond problem and how does C++ solve it?
> When a class inherits from two classes that share a common base, it gets two copies of that base, making member access ambiguous. C++ solves it with virtual inheritance, so the derived classes share a single base sub-object.

> [!question]- In what order do constructors run in inheritance?
> Base-class constructors run first, then derived-class constructors (top of the hierarchy down). In C++, destructors run in the reverse order.

---
[[oops-012-practice-access-modifiers|← Prev]] · [[00-oops-index|OOPs]] · [[oops-014-practice-inheritance|Next →]]

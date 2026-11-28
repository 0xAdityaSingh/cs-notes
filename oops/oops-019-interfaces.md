---
course: OOPs
kind: lesson
module: 3
module_name: "Advance OOPS features"
order: 19
title: "Interfaces"
difficulty: Core
tags: [oops, oops-module-3]
status: todo
---
# Interfaces

<span class="badge core">Core</span> <span class="badge topic">OOPs</span> <span class="badge topic">Module 3: Advance OOPS features</span>

> [!abstract] Concept
> An **interface** is a pure contract: a set of method signatures a class promises to provide, with no state of its own. A class can implement **many** interfaces, which is how Java gets multiple-type inheritance without the problems of multiple class inheritance.
>
> Since Java 8, interfaces can also have **default** methods (with a body, inherited unless overridden) and **static** methods; Java 9 added **private** helper methods. Fields in an interface are implicitly `public static final` constants. C++ has no `interface` keyword: the equivalent is an **abstract base class with only pure virtual functions** and a virtual destructor, and a class can inherit from several of them.

## Key Points

- Interface methods are implicitly `public abstract` (unless `default`, `static` or `private`); fields are implicitly `public static final`.
- A class `extends` one class but `implements` any number of interfaces.
- **Default methods** let you add behaviour to an interface without breaking existing implementers.
- If two interfaces give the same default method, the implementing class must override it and can pick one with `A.super.method()`.
- A **functional interface** has exactly one abstract method and can be implemented with a lambda (`Comparator`, `Runnable`).
- C++ equivalent: a class of pure virtual functions + `virtual ~I() = default;`; implement several with multiple inheritance.
- Use an interface for **capability** ("can fly", "is comparable"); use an abstract class when subclasses share **state or code**.

## Example

```mermaid
classDiagram
    class Flyable {
        <<interface>>
        +fly() String
        +altitudeLimit() int
    }
    class Swimmable {
        <<interface>>
        +swim() String
    }
    class Duck {
        +fly() String
        +swim() String
    }
    class Drone {
        +fly() String
        +altitudeLimit() int
    }
    Flyable <|.. Duck
    Swimmable <|.. Duck
    Flyable <|.. Drone
```

**Java**
```java
interface Flyable {
    String fly();
    default int altitudeLimit() { return 100; }    // default method: inherited unless overridden
    static String unit() { return "m"; }            // static method: called as Flyable.unit()
}

interface Swimmable {
    String swim();
}

class Duck implements Flyable, Swimmable {          // one class, two interfaces
    public String fly() { return "Duck flaps"; }
    public String swim() { return "Duck paddles"; }
}

class Drone implements Flyable {
    public String fly() { return "Drone spins rotors"; }
    @Override public int altitudeLimit() { return 120; }
}

public class Main {
    public static void main(String[] args) {
        Flyable[] flyers = { new Duck(), new Drone() };
        for (Flyable f : flyers)
            System.out.println(f.fly() + " up to " + f.altitudeLimit() + Flyable.unit());
        Swimmable s = new Duck();
        System.out.println(s.swim());
    }
}
```

**C++**
```cpp
#include <iostream>
#include <memory>
#include <string>
#include <vector>

struct Flyable {                                    // "interface": pure virtuals only
    virtual ~Flyable() = default;
    virtual std::string fly() const = 0;
    virtual int altitudeLimit() const { return 100; } // plays the role of a default method
    static std::string unit() { return "m"; }
};

struct Swimmable {
    virtual ~Swimmable() = default;
    virtual std::string swim() const = 0;
};

struct Duck : Flyable, Swimmable {                  // multiple inheritance of interfaces
    std::string fly() const override { return "Duck flaps"; }
    std::string swim() const override { return "Duck paddles"; }
};

struct Drone : Flyable {
    std::string fly() const override { return "Drone spins rotors"; }
    int altitudeLimit() const override { return 120; }
};

int main() {
    std::vector<std::unique_ptr<Flyable>> flyers;
    flyers.push_back(std::make_unique<Duck>());
    flyers.push_back(std::make_unique<Drone>());
    for (const auto& f : flyers)
        std::cout << f->fly() << " up to " << f->altitudeLimit() << Flyable::unit() << '\n';
    std::unique_ptr<Swimmable> s = std::make_unique<Duck>();
    std::cout << s->swim() << '\n';
}
```

Both print:
```text
Duck flaps up to 100m
Drone spins rotors up to 120m
Duck paddles
```

## Interview Questions

> [!question]- Abstract class vs interface in Java?
> An abstract class can have instance fields, constructors and any access level, and a class can extend only one. An interface has no instance state (only constants), its methods are public, and a class can implement many. Use an abstract class to share code and state among related classes; use an interface to describe a capability that unrelated classes can have.

> [!question]- What happens if a class implements two interfaces that both define the same default method?
> It's a compile error until the class overrides the method. Inside the override it can call a specific one with `InterfaceA.super.method()`.

> [!question]- How do you write an interface in C++?
> As an abstract class containing only pure virtual functions and a public virtual destructor, with no data members. Classes implement it by inheriting publicly and overriding every pure virtual; multiple inheritance lets a class implement several.

---
[[oops-018-practice-abstraction|← Prev]] · [[00-oops-index|OOPs]] · [[oops-020-practice-interfaces|Next →]]

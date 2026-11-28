---
course: OOPs
kind: lesson
module: 1
module_name: "Introduction to OOPS"
order: 3
title: "Classes and Objects"
difficulty: Basic
tags: [oops, oops-module-1]
status: todo
---
# Classes and Objects

<span class="badge basic">Basic</span> <span class="badge topic">OOPs</span> <span class="badge topic">Module 1: Introduction to OOPS</span>

> [!abstract] Concept
> A **class** is a user-defined type that describes what data an object holds and what it can do. An **object** is one instance of that class, with its own copy of the data. In Java, objects are always created on the heap with `new` and accessed through **references**. In C++, objects can live on the stack (`Car c;`) or the heap (`new Car` / `std::make_unique<Car>()`).

## Key Points

- A class declares **fields** (state) and **methods** (behaviour).
- Each object has its **own copy** of instance fields.
- Java: `Car c = new Car();` — `c` is a reference to a heap object. Assigning `Car d = c;` makes both refer to the **same** object.
- C++: `Car c;` creates the object directly; `Car d = c;` makes a **copy**. Use a pointer or reference to share.
- Unused Java objects are reclaimed by the garbage collector; C++ stack objects die at the end of their scope.
- Java's default value for an uninitialised field is `0`/`false`/`null`; C++ leaves plain fields uninitialised unless you give them a default.

## Example

**Java**
```java
public class Main {
    static class Car {
        String brand;
        int speed;

        void accelerate(int by) { speed += by; }
    }

    public static void main(String[] args) {
        Car a = new Car();
        a.brand = "Tata";
        a.accelerate(40);

        Car b = a;                 // b refers to the SAME object
        b.accelerate(10);

        System.out.println(a.brand + " speed: " + a.speed);   // Tata speed: 50
    }
}
```

**C++**
```cpp
#include <iostream>
#include <string>

class Car {
public:
    std::string brand;
    int speed = 0;
    void accelerate(int by) { speed += by; }
};

int main() {
    Car a;
    a.brand = "Tata";
    a.accelerate(40);

    Car b = a;                 // b is a COPY
    b.accelerate(10);
    Car& r = a;                // r is an alias, like a Java reference
    r.accelerate(5);

    std::cout << a.brand << " speed: " << a.speed << std::endl;   // Tata speed: 45
    std::cout << "copy speed: " << b.speed << std::endl;           // copy speed: 50
}
```

```mermaid
classDiagram
    class Car {
        +String brand
        +int speed
        +accelerate(int by) void
    }
```

## Interview Questions

> [!question]- What is the difference between a class and an object?
> A class is a blueprint or type definition; it takes no memory for instance data by itself. An object is a concrete instance created from the class at runtime, with its own copy of the instance fields.

> [!question]- In Java, what happens when you assign one object variable to another?
> Only the reference is copied. Both variables point to the same object, so changes through one are visible through the other. In C++, assigning objects copies the object unless you use pointers or references.

> [!question]- Where are objects stored in Java and in C++?
> Java objects always live on the heap (the variable holds a reference, possibly on the stack). In C++, objects can be on the stack, on the heap via new or smart pointers, or in static storage.

---
[[oops-002-what-is-oops|← Prev]] · [[00-oops-index|OOPs]] · [[oops-004-practice-classes-and-objects|Next →]]

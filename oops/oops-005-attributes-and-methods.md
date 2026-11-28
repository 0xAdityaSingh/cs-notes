---
course: OOPs
kind: lesson
module: 1
module_name: "Introduction to OOPS"
order: 5
title: "Attributes and Methods"
difficulty: Basic
tags: [oops, oops-module-1]
status: todo
---
# Attributes and Methods

<span class="badge basic">Basic</span> <span class="badge topic">OOPs</span> <span class="badge topic">Module 1: Introduction to OOPS</span>

> [!abstract] Concept
> **Attributes** (fields, member variables) hold an object's state; **methods** (member functions) define its behaviour and usually read or change that state. **Instance** attributes belong to each object; methods use `this` to refer to the current object. Methods can take parameters, return values, and be **overloaded** (same name, different parameter lists).

## Key Points

- Instance fields: one copy per object. (Class-level `static` fields come in a later lesson.)
- `this` refers to the current object: a reference in Java, a pointer (`this->`) in C++.
- **Getters/setters** read and update fields in a controlled way.
- **Method overloading:** same name, different parameter types or counts; resolved at compile time in both languages.
- Java passes everything **by value**, but for objects the value is the reference, so a method can modify the object, not rebind the caller's variable.
- C++ chooses explicitly: by value (copy), by reference (`T&`), or by `const T&` (read-only, no copy). Mark non-mutating methods `const`.

## Example

**Java**
```java
public class Main {
    static class Counter {
        private int value;                     // attribute

        void increment() { this.value++; }     // method that changes state
        void add(int n) { value += n; }        // overload 1
        void add(int a, int b) { value += a + b; }  // overload 2
        int getValue() { return value; }
    }

    static void bump(Counter c) { c.increment(); }   // modifies the caller's object

    public static void main(String[] args) {
        Counter c = new Counter();
        c.increment();
        c.add(5);
        c.add(2, 3);
        bump(c);
        System.out.println("Value: " + c.getValue());   // Value: 12
    }
}
```

**C++**
```cpp
#include <iostream>

class Counter {
    int value = 0;
public:
    void increment() { this->value++; }
    void add(int n) { value += n; }
    void add(int a, int b) { value += a + b; }
    int getValue() const { return value; }   // const: promises not to modify
};

void bump(Counter& c) { c.increment(); }      // by reference, like Java's object passing

int main() {
    Counter c;
    c.increment();
    c.add(5);
    c.add(2, 3);
    bump(c);
    std::cout << "Value: " << c.getValue() << std::endl;   // Value: 12
}
```

```mermaid
classDiagram
    class Counter {
        -int value
        +increment() void
        +add(int n) void
        +add(int a, int b) void
        +getValue() int
    }
```

## Interview Questions

> [!question]- Is Java pass-by-value or pass-by-reference?
> Always pass-by-value. For objects, the value passed is a copy of the reference, so the method can modify the object's state but can't make the caller's variable point to a different object.

> [!question]- What is method overloading?
> Defining several methods with the same name but different parameter lists (number or types). The compiler picks the right one at compile time. Return type alone can't distinguish overloads.

> [!question]- What does `this` mean?
> It refers to the current object the method was called on. It's used to access fields shadowed by parameters (this.name = name), pass the current object along, or chain calls. In C++ it's a pointer, so you write this->field.

---
[[oops-004-practice-classes-and-objects|← Prev]] · [[00-oops-index|OOPs]] · [[oops-006-practice-attributes-and-methods|Next →]]

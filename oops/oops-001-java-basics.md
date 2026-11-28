---
course: OOPs
kind: lesson
module: 1
module_name: "Introduction to OOPS"
order: 1
title: "Java Basics"
difficulty: Basic
tags: [oops, oops-module-1]
status: todo
---
# Java Basics

<span class="badge basic">Basic</span> <span class="badge topic">OOPs</span> <span class="badge topic">Module 1: Introduction to OOPS</span>

> [!abstract] Concept
> **Java** is a statically typed, object-oriented language that compiles source code (`.java`) into **bytecode** (`.class`), which runs on the **Java Virtual Machine (JVM)**. Because the JVM exists for every platform, the same bytecode runs anywhere: *write once, run anywhere*. C++, by contrast, compiles straight to native machine code for one platform.
>
> Every Java program lives inside classes; execution starts at `public static void main(String[] args)`.

## Key Points

- **JDK** (Development Kit) = compiler `javac` + tools + JRE. **JRE** (Runtime Environment) = JVM + standard library. **JVM** = executes bytecode, with a JIT compiler and garbage collector.
- **Primitive types:** `byte`, `short`, `int`, `long`, `float`, `double`, `char` (16-bit Unicode), `boolean`. Sizes are fixed on every platform, unlike C++ where `int`/`long` sizes vary.
- **Everything else is a reference type** (objects, arrays, `String`). Java has references but no pointer arithmetic.
- **`String` is immutable;** compare contents with `.equals()`, not `==` (which compares references). In C++, `std::string` is mutable and `==` compares contents.
- **Arrays** are objects with a `.length` field and bounds checking (`ArrayIndexOutOfBoundsException`). C++ raw arrays have no bounds checks; `std::vector::at()` does.
- **Memory** is managed by the **garbage collector**: there is no `delete` and no destructor. C++ uses RAII and destructors.
- Control flow (`if`, `switch`, `for`, enhanced `for`, `while`, `do-while`) looks almost identical in both languages.

## Example

The same small program in both languages: types, a string, an array and a loop.

**Java**
```java
public class Main {
    public static void main(String[] args) {
        int count = 3;
        double price = 19.5;
        boolean inStock = true;
        String name = "Pen";

        int[] marks = {90, 75, 82};
        int total = 0;
        for (int m : marks) {
            total += m;
        }

        System.out.println(name + " x" + count + " in stock: " + inStock);
        System.out.println("Price: " + price);
        System.out.println("Total marks: " + total + " of " + marks.length + " subjects");

        String a = new String("hi");
        String b = new String("hi");
        System.out.println(a == b);        // false: different objects
        System.out.println(a.equals(b));   // true: same contents
    }
}
```

**C++**
```cpp
#include <iostream>
#include <string>
#include <vector>

int main() {
    int count = 3;
    double price = 19.5;
    bool inStock = true;
    std::string name = "Pen";

    std::vector<int> marks = {90, 75, 82};
    int total = 0;
    for (int m : marks) {
        total += m;
    }

    std::cout << name << " x" << count << " in stock: " << std::boolalpha << inStock << std::endl;
    std::cout << "Price: " << price << std::endl;
    std::cout << "Total marks: " << total << " of " << marks.size() << " subjects" << std::endl;

    std::string a = "hi";
    std::string b = "hi";
    std::cout << (a == b) << std::endl;   // true: std::string compares contents
}
```

```mermaid
flowchart LR
    A["Main.java"] -->|javac| B["Main.class (bytecode)"]
    B -->|JVM: interpreter + JIT| C["Runs on any OS"]
    D["main.cpp"] -->|g++| E["Native executable"]
    E --> F["Runs on one OS/CPU"]
```

## Interview Questions

> [!question]- What is the difference between JDK, JRE and JVM?
> The JVM executes bytecode. The JRE is the JVM plus the standard class libraries, enough to run Java programs. The JDK is the JRE plus development tools like the javac compiler and debugger, needed to build programs.

> [!question]- Why does `==` on two Strings sometimes return false even when they look equal?
> `==` compares references (whether both variables point to the same object). Two separately created String objects with the same characters are different objects. Use `.equals()` to compare contents.

> [!question]- Why is Java called platform independent while C++ is not?
> Java compiles to bytecode for the JVM, and a JVM exists for each platform, so the same .class file runs everywhere. C++ compiles to native machine code for a specific OS and CPU, so it must be recompiled per platform.

---
[[00-oops-index|OOPs]] · [[oops-002-what-is-oops|Next →]]

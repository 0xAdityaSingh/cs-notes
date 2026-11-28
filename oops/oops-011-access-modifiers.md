---
course: OOPs
kind: lesson
module: 2
module_name: "Core Principles of OOPS"
order: 11
title: "Access Modifiers"
difficulty: Basic
tags: [oops, oops-module-2]
status: todo
---
# Access Modifiers

<span class="badge basic">Basic</span> <span class="badge topic">OOPs</span> <span class="badge topic">Module 2: Core Principles of OOPS</span>

> [!abstract] Concept
> **Access modifiers** control **who can see and use** a class's members. Java has **four** levels: `public`, `protected`, **package-private** (no keyword) and `private`. C++ has **three** (`public`, `protected`, `private`), applied in sections, plus `friend` to grant a specific function or class full access.

## Key Points

- **Java `private`:** only inside the same top-level class (nested classes share access).
- **Java package-private (default):** any class in the same package. C++ has no equivalent.
- **Java `protected`:** same package **plus** subclasses (even in other packages). C++ `protected`: only the class and its derived classes.
- **`public`:** everywhere.
- C++ `class` members default to `private`, `struct` members to `public`. Java top-level classes can only be `public` or package-private.
- C++ also has **inheritance access** (`class B : private A`), which Java lacks: Java inheritance is always public.
- Rule of thumb: start with the most restrictive level and widen only when needed.

## Example

| Access from | Java `private` | Java default | Java `protected` | Java `public` |
|---|---|---|---|---|
| Same class | Yes | Yes | Yes | Yes |
| Same package | No | Yes | Yes | Yes |
| Subclass, other package | No | No | Yes (via inheritance) | Yes |
| Anywhere else | No | No | No | Yes |

| Access from | C++ `private` | C++ `protected` | C++ `public` |
|---|---|---|---|
| Same class / `friend` | Yes | Yes | Yes |
| Derived class | No | Yes | Yes |
| Anywhere else | No | No | Yes |

**Java**
```java
// file: Main.java
public class Main {
    static class Account {
        public String owner = "Asha";     // anyone
        protected int tier = 1;           // package + subclasses
        int branch = 42;                  // package-private: same package only
        private double pin = 1234;        // this top-level class only (Main and its nested classes)
    }

    static class Premium extends Account {
        int upgrade() { return ++tier; }  // protected is visible to subclasses
    }

    public static void main(String[] args) {
        Premium p = new Premium();
        System.out.println(p.owner + " " + p.upgrade() + " " + p.branch);
        // p.pin is visible here only because Main encloses Account;
        // from another top-level class it would not compile.
    }
}
```

**C++**
```cpp
#include <iostream>
#include <string>

class Account {
public:
    std::string owner = "Asha";
protected:
    int tier = 1;
private:
    int pin = 1234;
    friend void audit(const Account& a);   // friend may read private members
};

class Premium : public Account {
public:
    int upgrade() { return ++tier; }       // protected is visible to derived classes
    // int leak() { return pin; }          // error: pin is private to Account
};

void audit(const Account& a) { std::cout << "pin ends in " << a.pin % 10 << "\n"; }

int main() {
    Premium p;
    std::cout << p.owner << " " << p.upgrade() << "\n";
    audit(p);
}
```

## Interview Questions

> [!question]- What are Java's four access levels?
> public (everywhere), protected (same package plus subclasses), package-private / default with no keyword (same package only) and private (only inside the top-level class).

> [!question]- How does Java's protected differ from C++'s protected?
> Java's protected also grants access to every class in the same package; C++'s protected is limited to the class itself, its derived classes and friends.

> [!question]- What is a friend in C++, and does Java have it?
> A friend function or class is given full access to another class's private and protected members. Java has no friend keyword; the closest is package-private access or nesting classes.

---
[[oops-010-practice-encapsulation|← Prev]] · [[00-oops-index|OOPs]] · [[oops-012-practice-access-modifiers|Next →]]

---
course: OOPs
kind: lesson
module: 4
module_name: "Relationships and Object Behaviour"
order: 27
title: "Object Cloning"
difficulty: Core
tags: [oops, oops-module-4]
status: todo
---
# Object Cloning

<span class="badge core">Core</span> <span class="badge topic">OOPs</span> <span class="badge topic">Module 4: Relationships and Object Behaviour</span>

> [!abstract] Concept
> **Cloning** creates a new object with the same state as an existing one. A **shallow copy** copies each field as-is, so reference fields (arrays, lists, other objects) are **shared** between original and copy. A **deep copy** also copies the objects those fields point to, so the two are fully independent.
>
> In Java, cloning goes through the `Cloneable` marker interface and `Object.clone()`. In C++, copying is built into the language through the **copy constructor** and **copy assignment operator**.

## Key Points

- Java: a class must implement `Cloneable`, or `Object.clone()` throws `CloneNotSupportedException`. `super.clone()` makes a **shallow** field-by-field copy.
- For a deep copy in Java, call `super.clone()` and then replace mutable reference fields with copies (`marks.clone()`, new lists).
- Many Java developers prefer a **copy constructor** or static factory (`new Student(other)`) over `clone()`: no checked exception, no casts, works with `final` fields.
- C++: the compiler-generated copy constructor copies each member. Value members (`std::vector`, `std::string`) are copied **deeply**; raw pointers and `shared_ptr` are copied **shallowly**.
- **Rule of three / five:** if a C++ class manages a resource (raw pointer), define the copy constructor, copy assignment and destructor (and move operations) together.
- Immutable fields (`String`, `int`) are safe to share, so they never need deep copying.

## Example

A shallow copy shares the `marks` array; a deep copy gets its own.

**Java**

```java
class Student implements Cloneable {
    String name;
    int[] marks;

    Student(String name, int[] marks) { this.name = name; this.marks = marks; }

    // shallow: Object.clone() copies each field; the array reference is shared
    Student shallowCopy() throws CloneNotSupportedException {
        return (Student) super.clone();
    }

    // deep: clone, then give the copy its own array
    @Override
    public Student clone() {
        try {
            Student copy = (Student) super.clone();
            copy.marks = marks.clone();
            return copy;
        } catch (CloneNotSupportedException e) {
            throw new AssertionError(e);   // can't happen: we implement Cloneable
        }
    }
}

public class Main {
    public static void main(String[] args) throws CloneNotSupportedException {
        Student s1 = new Student("Asha", new int[]{50, 60});
        Student shallow = s1.shallowCopy();
        shallow.marks[0] = 99;
        System.out.println("after shallow copy edit: original marks[0] = " + s1.marks[0]);

        Student s2 = new Student("Ravi", new int[]{50, 60});
        Student deep = s2.clone();
        deep.marks[0] = 99;
        System.out.println("after deep copy edit: original marks[0] = " + s2.marks[0]);
    }
}
```

**C++**

```cpp
#include <iostream>
#include <memory>
#include <string>
#include <utility>
#include <vector>

struct Student {
    std::string name;
    std::shared_ptr<std::vector<int>> marks;   // pointer member: the default copy is shallow

    Student(std::string n, std::vector<int> m)
        : name(std::move(n)), marks(std::make_shared<std::vector<int>>(std::move(m))) {}

    Student shallowCopy() const { return *this; }   // copies the pointer, shares the data

    Student deepCopy() const {
        Student copy = *this;
        copy.marks = std::make_shared<std::vector<int>>(*marks);   // own copy of the data
        return copy;
    }
};

int main() {
    Student s1("Asha", {50, 60});
    Student shallow = s1.shallowCopy();
    (*shallow.marks)[0] = 99;
    std::cout << "after shallow copy edit: original marks[0] = " << (*s1.marks)[0] << "\n";

    Student s2("Ravi", {50, 60});
    Student deep = s2.deepCopy();
    (*deep.marks)[0] = 99;
    std::cout << "after deep copy edit: original marks[0] = " << (*s2.marks)[0] << "\n";
}
```

Output (both):
```text
after shallow copy edit: original marks[0] = 99
after deep copy edit: original marks[0] = 50
```

Note: a C++ `std::vector<int>` **member** (instead of the pointer used here to mirror Java) would already be deep-copied by the default copy constructor.

## Interview Questions

> [!question]- Shallow copy vs deep copy?
> A shallow copy duplicates the top-level object but shares any referenced objects, so changing a shared array through the copy changes the original. A deep copy recursively copies referenced mutable objects, making the copy fully independent.

> [!question]- Why is Java's clone() often considered awkward?
> `Cloneable` is a marker interface with no `clone()` method, `Object.clone()` is protected and returns `Object` (needs a cast), it throws a checked exception, it bypasses constructors, and it can't reassign `final` fields for deep copies. Copy constructors or factories avoid all of this.

> [!question]- What is the rule of three in C++?
> If a class needs a custom destructor, copy constructor or copy assignment operator (usually because it owns a raw resource), it almost certainly needs all three. C++11 extends it to five with the move constructor and move assignment; using RAII members like `std::vector` or `unique_ptr` lets you follow the rule of zero instead.

---
[[oops-026-practice-composition|← Prev]] · [[00-oops-index|OOPs]] · [[oops-028-practice-object-cloning|Next →]]

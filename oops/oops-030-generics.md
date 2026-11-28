---
course: OOPs
kind: lesson
module: 5
module_name: "Advance Programming in OOPS"
order: 30
title: "Generics"
difficulty: Core
tags: [oops, oops-module-5]
status: todo
---
# Generics

<span class="badge core">Core</span> <span class="badge topic">OOPs</span> <span class="badge topic">Module 5: Advance Programming in OOPS</span>

> [!abstract] Concept
> **Generics** let you write a class or method once and use it with many types, while the compiler still checks types. A `Box<String>` can only hold strings, and getting the value back needs no cast.
>
> Java generics are a **compile-time** feature implemented by **type erasure**: after checking, type parameters are erased to their bound (usually `Object`). C++ **templates** work differently: the compiler generates a separate, fully typed copy of the code for each type used.

## Key Points

- Generic class `Box<T>`, generic method `static <T> T first(List<T> xs)`; the diamond `new Box<>(...)` infers the type.
- **Bounded type parameter:** `<T extends Comparable<T>>` restricts T to types that can be compared.
- **Wildcards:** `List<? extends Number>` (read numbers out, "producer extends"), `List<? super Integer>` (write integers in, "consumer super"): the **PECS** rule.
- **Type erasure:** no generic type info at runtime, so you can't do `new T()`, `T[]`, `instanceof List<String>`, or use primitives (`List<int>` → use `List<Integer>`).
- Generics are **invariant:** `List<Integer>` is not a `List<Number>`, even though `Integer` is a `Number`.
- C++ templates are instantiated per type (no erasure, works with `int` directly); constraints use `static_assert`, SFINAE or C++20 **concepts**.

## Example

**Java**

```java
import java.util.List;

class Box<T> {
    private final T value;
    Box(T value) { this.value = value; }
    T get() { return value; }
}

public class Main {
    // bounded type parameter: T must be comparable to itself
    static <T extends Comparable<T>> T max(List<T> items) {
        T best = items.get(0);
        for (T item : items) if (item.compareTo(best) > 0) best = item;
        return best;
    }

    // upper-bounded wildcard: accepts List<Integer>, List<Double>, List<Number>
    static double sum(List<? extends Number> nums) {
        double total = 0;
        for (Number n : nums) total += n.doubleValue();
        return total;
    }

    public static void main(String[] args) {
        Box<String> box = new Box<>("hello");
        System.out.println("Box holds: " + box.get());
        System.out.println("max(3, 7, 5) = " + max(List.of(3, 7, 5)));
        System.out.println("max(pear, apple) = " + max(List.of("pear", "apple")));
        System.out.println("sum = " + sum(List.of(1.0, 2.5, 3.0)));
    }
}
```

**C++**

```cpp
#include <iostream>
#include <string>
#include <type_traits>
#include <utility>
#include <vector>

template <typename T>
class Box {
    T value;
public:
    explicit Box(T v) : value(std::move(v)) {}
    const T& get() const { return value; }
};

template <typename T>
T maxOf(const std::vector<T>& items) {          // works for any T with operator<
    T best = items[0];
    for (const T& item : items) if (best < item) best = item;
    return best;
}

template <typename T>
double sum(const std::vector<T>& nums) {
    static_assert(std::is_arithmetic_v<T>, "sum needs numbers");   // like List<? extends Number>
    double total = 0;
    for (const T& n : nums) total += n;
    return total;
}

int main() {
    Box<std::string> box("hello");
    std::cout << "Box holds: " << box.get() << "\n";
    std::cout << "max(3, 7, 5) = " << maxOf(std::vector<int>{3, 7, 5}) << "\n";
    std::cout << "max(pear, apple) = " << maxOf(std::vector<std::string>{"pear", "apple"}) << "\n";
    std::cout << "sum = " << sum(std::vector<double>{1.0, 2.5, 3.0}) << "\n";
}
```

Output (both):
```text
Box holds: hello
max(3, 7, 5) = 7
max(pear, apple) = pear
sum = 6.5
```

## Interview Questions

> [!question]- What is type erasure?
> Java checks generic types at compile time, then removes them: `Box<String>` and `Box<Integer>` become the same `Box` class at runtime, with casts inserted where values come out. That keeps compatibility with pre-generics code but means generic type information isn't available at runtime.

> [!question]- Explain ? extends T vs ? super T.
> `? extends T` accepts a list of T or any subtype; you can safely read elements as T but can't add to it. `? super T` accepts a list of T or any supertype; you can add T values but only read them as Object. Remember PECS: Producer Extends, Consumer Super.

> [!question]- How do Java generics differ from C++ templates?
> Java generics are erased and share one compiled class, only work with reference types, and are constrained with bounds. C++ templates generate separate code per type argument (including primitives), are checked when instantiated, can take non-type parameters like sizes, and are constrained with concepts or static_assert.

---
[[oops-029-exception-handling|← Prev]] · [[00-oops-index|OOPs]] · [[oops-031-file-handling|Next →]]

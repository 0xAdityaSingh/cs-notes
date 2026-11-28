---
course: OOPs
kind: practice
module: 2
module_name: "Core Principles of OOPS"
order: 10
title: "Practice (Encapsulation)"
difficulty: Core
tags: [oops, oops-module-2, practice]
status: todo
---
# Practice (Encapsulation)

<span class="badge core">Core</span> <span class="badge topic">Practice</span> <span class="badge topic">Module 2: Core Principles of OOPS</span>

> [!abstract] Problem
> Write a `Temperature` class that stores a temperature in **Celsius** in a private field.
> - The constructor and the setter `setCelsius` must **reject** values below absolute zero (`-273.15`) by leaving the current value unchanged and returning/printing an error.
> - Provide `getCelsius()` and `getFahrenheit()` (`F = C * 9 / 5 + 32`).
>
> In `main`, create a temperature of 25, print both scales, try to set it to -300, then set it to 100 and print both scales again. Print values with **one decimal place**.

## Expected Output

```text
25.0 C = 77.0 F
Rejected: -300.0 is below absolute zero
100.0 C = 212.0 F
```

## Hints

> [!tip]- Hint 1
> Keep the field private and put the validation in one place, the setter, then call it from the constructor too.

> [!tip]- Hint 2
> Format with one decimal: `String.format("%.1f", x)` in Java, `std::fixed << std::setprecision(1)` in C++.

## Approach

> [!note]- Approach
> The only way to change the temperature is `setCelsius`, which checks the absolute-zero invariant before assigning. Fahrenheit is computed on demand from the stored Celsius value, so the two can never disagree.

## Solution

> [!success]- Java
> ```java
> public class Main {
>     static class Temperature {
>         private static final double ABSOLUTE_ZERO = -273.15;
>         private double celsius;
>
>         Temperature(double celsius) { setCelsius(celsius); }
>
>         boolean setCelsius(double c) {
>             if (c < ABSOLUTE_ZERO) {
>                 System.out.printf("Rejected: %.1f is below absolute zero%n", c);
>                 return false;
>             }
>             celsius = c;
>             return true;
>         }
>
>         double getCelsius() { return celsius; }
>         double getFahrenheit() { return celsius * 9 / 5 + 32; }
>     }
>
>     static void show(Temperature t) {
>         System.out.printf("%.1f C = %.1f F%n", t.getCelsius(), t.getFahrenheit());
>     }
>
>     public static void main(String[] args) {
>         Temperature t = new Temperature(25);
>         show(t);
>         t.setCelsius(-300);
>         t.setCelsius(100);
>         show(t);
>     }
> }
> ```

> [!success]- C++
> ```cpp
> #include <iomanip>
> #include <iostream>
>
> class Temperature {
>     static constexpr double ABSOLUTE_ZERO = -273.15;
>     double celsius = 0;
> public:
>     explicit Temperature(double c) { setCelsius(c); }
>
>     bool setCelsius(double c) {
>         if (c < ABSOLUTE_ZERO) {
>             std::cout << "Rejected: " << c << " is below absolute zero\n";
>             return false;
>         }
>         celsius = c;
>         return true;
>     }
>
>     double getCelsius() const { return celsius; }
>     double getFahrenheit() const { return celsius * 9 / 5 + 32; }
> };
>
> void show(const Temperature& t) {
>     std::cout << t.getCelsius() << " C = " << t.getFahrenheit() << " F\n";
> }
>
> int main() {
>     std::cout << std::fixed << std::setprecision(1);
>     Temperature t(25);
>     show(t);
>     t.setCelsius(-300);
>     t.setCelsius(100);
>     show(t);
> }
> ```

---
[[oops-009-encapsulation|← Prev]] · [[00-oops-index|OOPs]] · [[oops-011-access-modifiers|Next →]]

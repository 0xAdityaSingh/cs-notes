---
course: OOPs
kind: practice
module: 2
module_name: "Core Principles of OOPS"
order: 14
title: "Practice (Inheritance)"
difficulty: Core
tags: [oops, oops-module-2, practice]
status: todo
---
# Practice (Inheritance)

<span class="badge core">Core</span> <span class="badge topic">Practice</span> <span class="badge topic">Module 2: Core Principles of OOPS</span>

> [!abstract] Problem
> Create an `Employee` base class with a `name` and a `baseSalary`, and a method `pay()` that returns the base salary.
> - `Manager` extends `Employee` and adds a `bonus`; its `pay()` returns `baseSalary + bonus`, reusing the base implementation.
> - `Intern` extends `Employee`; its `pay()` returns **half** the base salary.
>
> In `main`, create a manager (Riya, 80000, bonus 15000) and an intern (Kabir, 30000). Print each person's name and pay.

## Expected Output

```text
Riya earns 95000
Kabir earns 15000
```

## Hints

> [!tip]- Hint 1
> Call the parent's implementation from the override: `super.pay()` in Java, `Employee::pay()` in C++.

> [!tip]- Hint 2
> Use integer types (`long` / `long long`) so the output has no decimals.

## Approach

> [!note]- Approach
> The base class holds the shared state and the default behaviour. Each subclass overrides `pay()`, reusing the parent's result instead of duplicating the formula. Constructors pass the shared fields up to the base constructor.

## Solution

> [!success]- Java
> ```java
> public class Main {
>     static class Employee {
>         protected final String name;
>         protected final long baseSalary;
>
>         Employee(String name, long baseSalary) { this.name = name; this.baseSalary = baseSalary; }
>
>         long pay() { return baseSalary; }
>     }
>
>     static class Manager extends Employee {
>         private final long bonus;
>
>         Manager(String name, long baseSalary, long bonus) { super(name, baseSalary); this.bonus = bonus; }
>
>         @Override long pay() { return super.pay() + bonus; }
>     }
>
>     static class Intern extends Employee {
>         Intern(String name, long baseSalary) { super(name, baseSalary); }
>
>         @Override long pay() { return super.pay() / 2; }
>     }
>
>     public static void main(String[] args) {
>         Employee[] staff = { new Manager("Riya", 80000, 15000), new Intern("Kabir", 30000) };
>         for (Employee e : staff) System.out.println(e.name + " earns " + e.pay());
>     }
> }
> ```

> [!success]- C++
> ```cpp
> #include <iostream>
> #include <memory>
> #include <string>
> #include <vector>
>
> class Employee {
> protected:
>     std::string name;
>     long long baseSalary;
> public:
>     Employee(std::string n, long long base) : name(std::move(n)), baseSalary(base) {}
>     virtual ~Employee() = default;
>     virtual long long pay() const { return baseSalary; }
>     const std::string& getName() const { return name; }
> };
>
> class Manager : public Employee {
>     long long bonus;
> public:
>     Manager(std::string n, long long base, long long b) : Employee(std::move(n), base), bonus(b) {}
>     long long pay() const override { return Employee::pay() + bonus; }
> };
>
> class Intern : public Employee {
> public:
>     Intern(std::string n, long long base) : Employee(std::move(n), base) {}
>     long long pay() const override { return Employee::pay() / 2; }
> };
>
> int main() {
>     std::vector<std::unique_ptr<Employee>> staff;
>     staff.push_back(std::make_unique<Manager>("Riya", 80000, 15000));
>     staff.push_back(std::make_unique<Intern>("Kabir", 30000));
>     for (const auto& e : staff) std::cout << e->getName() << " earns " << e->pay() << "\n";
> }
> ```

---
[[oops-013-inheritance|← Prev]] · [[00-oops-index|OOPs]] · [[oops-015-polymorphism|Next →]]

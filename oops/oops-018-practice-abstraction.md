---
course: OOPs
kind: practice
module: 3
module_name: "Advance OOPS features"
order: 18
title: "Practice (Abstraction)"
difficulty: Core
tags: [oops, oops-module-3, practice]
status: todo
---
# Practice (Abstraction)

<span class="badge core">Core</span> <span class="badge topic">Practice</span> <span class="badge topic">Module 3: Advance OOPS features</span>

> [!abstract] Problem
> Model a payroll system with abstraction.
>
> - Create an abstract class `Employee` with a `name`, an abstract method `monthlyPay()` and a concrete method `payslip()` that returns `"<name>: <pay>"` with the pay printed to 2 decimal places.
> - `SalariedEmployee` is paid `annualSalary / 12`.
> - `HourlyEmployee` is paid `hours * rate`, with hours above 160 paid at **1.5x** the rate.
> - In `main`, create `SalariedEmployee("Asha", 1200000)`, `HourlyEmployee("Ben", 150, 500)` and `HourlyEmployee("Chen", 170, 400)`, print each payslip, then print the total payroll.

## Expected Output

```text
Asha: 100000.00
Ben: 75000.00
Chen: 70000.00
Total: 245000.00
```

## Hints

> [!tip]- Hint 1
> `payslip()` only needs `name` and `monthlyPay()`, so it can live in the abstract base class and call the abstract method.

> [!tip]- Hint 2
> For overtime: regular pay covers `min(hours, 160)`, and the extra `max(0, hours - 160)` hours are paid at `rate * 1.5`.

## Approach

> [!note]- Approach
> Put everything shared in the abstract base: the name, the payslip formatting and the total calculation loop works on the base type. Each subclass implements only its own pay rule. `main` stores all employees as the base type and never needs to know which kind each one is.
>
> Chen: `160 * 400 + 10 * 400 * 1.5 = 64000 + 6000 = 70000`.

## Solution

> [!success]- Java
> ```java
> import java.util.List;
>
> abstract class Employee {
>     protected final String name;
>     Employee(String name) { this.name = name; }
>
>     abstract double monthlyPay();
>
>     String payslip() { return name + ": " + String.format("%.2f", monthlyPay()); }
> }
>
> class SalariedEmployee extends Employee {
>     private final double annualSalary;
>     SalariedEmployee(String name, double annualSalary) { super(name); this.annualSalary = annualSalary; }
>     @Override double monthlyPay() { return annualSalary / 12; }
> }
>
> class HourlyEmployee extends Employee {
>     private final double hours, rate;
>     HourlyEmployee(String name, double hours, double rate) { super(name); this.hours = hours; this.rate = rate; }
>     @Override double monthlyPay() {
>         double regular = Math.min(hours, 160) * rate;
>         double overtime = Math.max(0, hours - 160) * rate * 1.5;
>         return regular + overtime;
>     }
> }
>
> public class Main {
>     public static void main(String[] args) {
>         List<Employee> staff = List.of(
>             new SalariedEmployee("Asha", 1200000),
>             new HourlyEmployee("Ben", 150, 500),
>             new HourlyEmployee("Chen", 170, 400));
>         double total = 0;
>         for (Employee e : staff) {
>             System.out.println(e.payslip());
>             total += e.monthlyPay();
>         }
>         System.out.println("Total: " + String.format("%.2f", total));
>     }
> }
> ```

> [!success]- C++
> ```cpp
> #include <algorithm>
> #include <cstdio>
> #include <memory>
> #include <string>
> #include <vector>
>
> class Employee {
> protected:
>     std::string name;
> public:
>     explicit Employee(std::string n) : name(std::move(n)) {}
>     virtual ~Employee() = default;
>     virtual double monthlyPay() const = 0;
>     std::string payslip() const {
>         char buf[32];
>         std::snprintf(buf, sizeof buf, "%.2f", monthlyPay());
>         return name + ": " + buf;
>     }
> };
>
> class SalariedEmployee : public Employee {
>     double annualSalary;
> public:
>     SalariedEmployee(std::string n, double s) : Employee(std::move(n)), annualSalary(s) {}
>     double monthlyPay() const override { return annualSalary / 12; }
> };
>
> class HourlyEmployee : public Employee {
>     double hours, rate;
> public:
>     HourlyEmployee(std::string n, double h, double r) : Employee(std::move(n)), hours(h), rate(r) {}
>     double monthlyPay() const override {
>         double regular = std::min(hours, 160.0) * rate;
>         double overtime = std::max(0.0, hours - 160) * rate * 1.5;
>         return regular + overtime;
>     }
> };
>
> int main() {
>     std::vector<std::unique_ptr<Employee>> staff;
>     staff.push_back(std::make_unique<SalariedEmployee>("Asha", 1200000));
>     staff.push_back(std::make_unique<HourlyEmployee>("Ben", 150, 500));
>     staff.push_back(std::make_unique<HourlyEmployee>("Chen", 170, 400));
>     double total = 0;
>     for (const auto& e : staff) {
>         std::printf("%s\n", e->payslip().c_str());
>         total += e->monthlyPay();
>     }
>     std::printf("Total: %.2f\n", total);
> }
> ```

---
[[oops-017-abstraction|← Prev]] · [[00-oops-index|OOPs]] · [[oops-019-interfaces|Next →]]

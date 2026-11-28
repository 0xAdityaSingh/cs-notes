---
course: OOPs
kind: lesson
module: 5
module_name: "Advance Programming in OOPS"
order: 29
title: "Exception Handling"
difficulty: Core
tags: [oops, oops-module-5]
status: todo
---
# Exception Handling

<span class="badge core">Core</span> <span class="badge topic">OOPs</span> <span class="badge topic">Module 5: Advance Programming in OOPS</span>

> [!abstract] Concept
> An **exception** signals that something went wrong and transfers control from the point of failure to the nearest matching **handler**, unwinding the call stack on the way. This separates the normal path from error handling and stops errors from being silently ignored.
>
> Java splits exceptions into **checked** (the compiler forces you to catch or declare them) and **unchecked** (`RuntimeException` and its subclasses). C++ has only unchecked exceptions and relies on **RAII** (destructors) for cleanup instead of `finally`.

## Key Points

- Java hierarchy: `Throwable` → `Error` (JVM problems, don't catch) and `Exception` → checked exceptions, plus `RuntimeException` (unchecked).
- **Checked:** recoverable conditions the caller should plan for (`IOException`, custom business errors); must be caught or declared with `throws`.
- **Unchecked:** programming bugs (`NullPointerException`, `IllegalArgumentException`); no declaration needed.
- `try` / `catch` / `finally`: `finally` runs whether or not an exception occurred. **try-with-resources** closes `AutoCloseable` objects automatically.
- C++: throw any type (prefer classes derived from `std::exception`), catch by **const reference**, and let destructors do the cleanup (RAII).
- Good practice: throw specific exception types, include useful messages, don't swallow exceptions, and don't use exceptions for normal control flow.

## Example

```mermaid
classDiagram
    Throwable <|-- Error
    Throwable <|-- Exception
    Exception <|-- RuntimeException
    Exception <|-- IOException
    Exception <|-- InsufficientFundsException
    RuntimeException <|-- IllegalArgumentException
    RuntimeException <|-- NullPointerException
```

A custom **checked** exception for a business rule:

**Java**

```java
class InsufficientFundsException extends Exception {        // checked: callers must handle or declare it
    InsufficientFundsException(String msg) { super(msg); }
}

class Account {
    private int balance;
    Account(int balance) { this.balance = balance; }

    void withdraw(int amount) throws InsufficientFundsException {
        if (amount <= 0) throw new IllegalArgumentException("amount must be positive");   // unchecked
        if (amount > balance)
            throw new InsufficientFundsException("insufficient funds: balance " + balance + ", requested " + amount);
        balance -= amount;
        System.out.println("Withdrew " + amount + ", balance " + balance);
    }
}

public class Main {
    public static void main(String[] args) {
        Account acc = new Account(100);
        try {
            acc.withdraw(30);
            acc.withdraw(100);
        } catch (InsufficientFundsException e) {
            System.out.println("Error: " + e.getMessage());
        } finally {
            System.out.println("done");
        }
    }
}
```

**C++**

```cpp
#include <iostream>
#include <stdexcept>
#include <string>

class InsufficientFunds : public std::runtime_error {
public:
    using std::runtime_error::runtime_error;
};

class Account {
    int balance;
public:
    explicit Account(int b) : balance(b) {}

    void withdraw(int amount) {
        if (amount <= 0) throw std::invalid_argument("amount must be positive");
        if (amount > balance)
            throw InsufficientFunds("insufficient funds: balance " + std::to_string(balance) +
                                    ", requested " + std::to_string(amount));
        balance -= amount;
        std::cout << "Withdrew " << amount << ", balance " << balance << "\n";
    }
};

struct Finally {   // C++ has no finally: a destructor runs on every exit path (RAII)
    ~Finally() { std::cout << "done\n"; }
};

int main() {
    Account acc(100);
    Finally f;     // runs when main returns, after the handler below
    try {
        acc.withdraw(30);
        acc.withdraw(100);
    } catch (const InsufficientFunds& e) {
        std::cout << "Error: " << e.what() << "\n";
    }
}
```

Output (both):
```text
Withdrew 30, balance 70
Error: insufficient funds: balance 70, requested 100
done
```

## Interview Questions

> [!question]- Checked vs unchecked exceptions in Java?
> Checked exceptions extend `Exception` (but not `RuntimeException`) and must be caught or declared with `throws`; they represent recoverable conditions like I/O failures. Unchecked exceptions extend `RuntimeException`, don't need declaring, and usually indicate programming errors like null dereferences or bad arguments.

> [!question]- Does finally always run?
> It runs after the try block whether it completes normally, returns, or throws, including when a catch block itself throws. The exceptions are the JVM exiting (`System.exit`), the thread being killed, or the machine crashing.

> [!question]- How does C++ do cleanup without finally?
> Through RAII: resources are owned by objects whose destructors release them. When an exception unwinds the stack, destructors of all fully constructed local objects run automatically, so files close and locks release on every exit path.

---
[[oops-028-practice-object-cloning|← Prev]] · [[00-oops-index|OOPs]] · [[oops-030-generics|Next →]]

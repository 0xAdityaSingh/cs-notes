---
course: Low-Level Design
module: 4
module_name: "Creational Design Patterns"
order: 11
title: "Singleton Design Pattern"
difficulty: Core
tags: [lld, lld-module-4]
status: todo
---
# Singleton Design Pattern

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 4: Creational Design Patterns</span>

> [!abstract] Concept
> **Singleton** ensures a class has **exactly one instance** and provides a **global access point** to it. The constructor is private, copying is disabled, and a static method returns the one instance. In C++ the simplest thread-safe version is the **Meyers singleton**: a function-local `static` object, which C++11 guarantees is initialised exactly once even with concurrent callers.

## Key Points

- Private constructor, deleted copy constructor and copy assignment, static `getInstance()`.
- **Eager** initialisation: created at program start. **Lazy**: created on first use.
- **Thread safety:** a naive `if (!instance) instance = new T;` races. Use a Meyers singleton (C++11 magic statics) or `std::call_once`.
- **Double-checked locking** is easy to get wrong without atomics; prefer the two options above.
- Typical uses: logger, configuration, connection pool, hardware access.
- Downsides: hidden **global state**, hard to **unit test** (can't swap it for a mock), tight coupling. Often better to create one instance and **inject** it.

## Example

**Problem:** some resources (a config store, a logger) must exist once, and everyone must reach the same instance.

```mermaid
classDiagram
    class Logger {
        -Logger()
        +getInstance()$ Logger&
        +log(msg) void
    }
    class Client
    Client --> Logger : uses getInstance()
```

```cpp
#include <iostream>
#include <mutex>
#include <string>
#include <thread>
#include <vector>

// Meyers singleton: C++11 guarantees the static local is initialised once, thread-safely.
class Logger {
public:
    static Logger& getInstance() {
        static Logger instance;
        return instance;
    }
    Logger(const Logger&) = delete;
    Logger& operator=(const Logger&) = delete;

    void log(const std::string& msg) {
        std::lock_guard<std::mutex> lock(mu_);  // the instance is shared, so its state needs a lock too
        ++count_;
        std::cout << "[" << count_ << "] " << msg << "\n";
    }
    int count() const { return count_; }

private:
    Logger() { std::cout << "Logger created once\n"; }
    std::mutex mu_;
    int count_ = 0;
};

// Alternative: explicit lazy init with std::call_once.
class Config {
public:
    static Config& getInstance() {
        std::call_once(flag_, [] { instance_ = new Config(); });
        return *instance_;
    }
    std::string env = "prod";
private:
    Config() = default;
    static std::once_flag flag_;
    static Config* instance_;
};
std::once_flag Config::flag_;
Config* Config::instance_ = nullptr;

int main() {
    std::vector<std::thread> threads;
    for (int i = 0; i < 4; i++)
        threads.emplace_back([i] { Logger::getInstance().log("hello from thread " + std::to_string(i)); });
    for (auto& t : threads) t.join();

    std::cout << "same logger: " << (&Logger::getInstance() == &Logger::getInstance()) << "\n";
    std::cout << "same config: " << (&Config::getInstance() == &Config::getInstance()) << "\n";
    return Logger::getInstance().count() == 4 ? 0 : 1;
}
```

**When to use:** exactly one instance is a real requirement, not a convenience. **Pitfalls:** global mutable state, hidden dependencies, hard-to-mock tests, and static initialisation/destruction order problems across translation units.

## Interview Questions

> [!question]- How do you make a Singleton thread-safe in C++?
> Use a Meyers singleton (a function-local static, whose initialisation C++11 guarantees happens exactly once even under concurrent calls) or std::call_once with a std::once_flag. Note that this only makes creation safe; any mutable state inside the singleton still needs its own synchronization.

> [!question]- Why is Singleton often called an anti-pattern?
> It introduces global mutable state, hides dependencies (classes reach out to getInstance instead of receiving what they need), makes unit testing hard because it can't easily be replaced with a mock, and couples code to a concrete class. Dependency injection of a single instance usually gives the same benefit without these costs.

> [!question]- How do you prevent copies of a Singleton?
> Delete the copy constructor and copy assignment operator (and usually leave move operations undeclared), and keep the constructor private so only getInstance can create the object.

---
[[lld-010-introduction-to-design-patterns|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-012-factory-method|Next →]]

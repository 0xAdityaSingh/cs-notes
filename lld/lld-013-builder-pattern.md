---
course: Low-Level Design
module: 4
module_name: "Creational Design Patterns"
order: 13
title: "Builder Pattern"
difficulty: Core
tags: [lld, lld-module-4]
status: todo
---
# Builder Pattern

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 4: Creational Design Patterns</span>

> [!abstract] Concept
> **Builder** separates the **construction of a complex object** from its representation, letting you build it **step by step**. Instead of a constructor with ten parameters (many optional), the client calls readable, chainable setter-like methods and finally `build()`, which can **validate** the whole object before returning it.

## Key Points

- Solves the **telescoping constructor** problem: `Pizza(size, cheese, pepperoni, olives, crust, ...)` is unreadable and error-prone.
- A **fluent interface** (`builder.setX().setY().build()`) reads like a sentence.
- `build()` is the single place to **validate** required fields and invariants.
- The built object can be **immutable**: all fields set once by the builder.
- GoF variant adds a **Director** that runs a fixed sequence of steps (e.g. `buildMinimalCar`, `buildSportsCar`).
- Cost: an extra class per product; overkill for objects with two or three fields.

## Example

**Problem:** an HTTP request has a required URL and many optional parts (method, headers, body, timeout).

```mermaid
classDiagram
    class HttpRequest {
        -method string
        -url string
        -headers map
        -body string
        -timeoutMs int
        +describe() string
    }
    class HttpRequestBuilder {
        +url(u) HttpRequestBuilder&
        +method(m) HttpRequestBuilder&
        +header(k, v) HttpRequestBuilder&
        +body(b) HttpRequestBuilder&
        +timeout(ms) HttpRequestBuilder&
        +build() HttpRequest
    }
    HttpRequestBuilder ..> HttpRequest : builds
```

```cpp
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>

class HttpRequest {
public:
    std::string describe() const {
        std::string s = method_ + " " + url_ + " (timeout " + std::to_string(timeoutMs_) + "ms)";
        for (auto& [k, v] : headers_) s += "\n  " + k + ": " + v;
        if (!body_.empty()) s += "\n  body: " + body_;
        return s;
    }
private:
    friend class HttpRequestBuilder;  // only the builder sets fields
    HttpRequest() = default;
    std::string method_ = "GET", url_, body_;
    std::map<std::string, std::string> headers_;
    int timeoutMs_ = 5000;
};

class HttpRequestBuilder {
public:
    HttpRequestBuilder& url(std::string u) { req_.url_ = std::move(u); return *this; }
    HttpRequestBuilder& method(std::string m) { req_.method_ = std::move(m); return *this; }
    HttpRequestBuilder& header(std::string k, std::string v) { req_.headers_[std::move(k)] = std::move(v); return *this; }
    HttpRequestBuilder& body(std::string b) { req_.body_ = std::move(b); return *this; }
    HttpRequestBuilder& timeout(int ms) { req_.timeoutMs_ = ms; return *this; }
    HttpRequest build() const {
        if (req_.url_.empty()) throw std::invalid_argument("url is required");
        if (req_.method_ == "GET" && !req_.body_.empty()) throw std::invalid_argument("GET cannot have a body");
        return req_;
    }
private:
    HttpRequest req_;
};

int main() {
    HttpRequest req = HttpRequestBuilder()
        .url("https://api.example.com/orders")
        .method("POST")
        .header("Content-Type", "application/json")
        .body(R"({"item": 42})")
        .timeout(2000)
        .build();
    std::cout << req.describe() << "\n";

    try { HttpRequestBuilder().method("GET").build(); }
    catch (const std::exception& e) { std::cout << "rejected: " << e.what() << "\n"; }
}
```

**When to use:** many optional parameters, or construction needs validation or multiple steps. **Pitfalls:** don't add a builder to a class with two fields; keep `build()` responsible for validation so invalid objects can never exist.

## Interview Questions

> [!question]- What problem does the Builder pattern solve?
> Constructing complex objects with many (often optional) parameters. It replaces telescoping constructors with readable step-by-step calls and a final build() that can validate the result.

> [!question]- What is the role of the Director in Builder?
> The Director encapsulates a standard sequence of building steps (e.g. a 'basic car' recipe) so clients can reuse common configurations. It's optional; many modern builders are used directly by the client with a fluent interface.

> [!question]- Builder vs Factory?
> A factory creates an object in one call and decides which type to create. A builder creates one (usually complex) object step by step, letting the client choose which parts to set, with validation at the end.

---
[[lld-012-factory-method|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-014-abstract-factory|Next →]]

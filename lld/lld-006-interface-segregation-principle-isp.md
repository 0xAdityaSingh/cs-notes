---
course: Low-Level Design
module: 2
module_name: "Solid Principles"
order: 6
title: "Interface Segregation Principle (ISP)"
difficulty: Core
tags: [lld, lld-module-2]
status: todo
---
# Interface Segregation Principle (ISP)

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 2: Solid Principles</span>

> [!abstract] Concept
> The **Interface Segregation Principle (ISP)** says **clients shouldn't be forced to depend on methods they don't use**. Instead of one fat interface, define several small, role-specific interfaces, and let classes implement only the ones that apply.

## Key Points

- Fat interfaces force implementers to write dummy or throwing methods (which often also breaks LSP).
- Changes to unused methods still force recompiles or redeploys of every client.
- Split by **client needs / roles** (e.g. `Printer`, `Scanner`, `Fax`).
- A class may implement several small interfaces.
- Related to SRP, but focused on interfaces seen by clients.

## Example

**Violates ISP:** a basic printer is forced to implement scanning and faxing.

```cpp
#include <stdexcept>

class Machine {
public:
    virtual ~Machine() = default;
    virtual void print() = 0;
    virtual void scan() = 0;
    virtual void fax() = 0;
};

class BasicPrinter : public Machine {
public:
    void print() override {}
    void scan() override { throw std::logic_error("not supported"); }
    void fax() override  { throw std::logic_error("not supported"); }
};
```

**Follows ISP:** small role interfaces; each device picks what it supports.

```cpp
#include <iostream>

class Printer { public: virtual ~Printer() = default; virtual void print() = 0; };
class Scanner { public: virtual ~Scanner() = default; virtual void scan() = 0; };

class BasicPrinter : public Printer {
public:
    void print() override { std::cout << "printing\n"; }
};

class MultiFunctionDevice : public Printer, public Scanner {
public:
    void print() override { std::cout << "mfd printing\n"; }
    void scan() override  { std::cout << "mfd scanning\n"; }
};

void printJob(Printer& p) { p.print(); }   // depends only on what it needs

int main() {
    BasicPrinter bp;
    MultiFunctionDevice mfd;
    printJob(bp);
    printJob(mfd);
    mfd.scan();
}
```

```mermaid
classDiagram
    class Printer {
        <<interface>>
        +print()
    }
    class Scanner {
        <<interface>>
        +scan()
    }
    class BasicPrinter
    class MultiFunctionDevice
    Printer <|.. BasicPrinter
    Printer <|.. MultiFunctionDevice
    Scanner <|.. MultiFunctionDevice
```

## Interview Questions

> [!question]- What is the Interface Segregation Principle?
> Clients should not be forced to depend on interfaces they don't use; prefer many small, client-specific interfaces over one general-purpose interface.

> [!question]- How does violating ISP often lead to violating LSP?
> Implementers of a fat interface end up throwing or doing nothing for methods they can't support, so they can't be substituted wherever the interface is expected.

> [!question]- How do you fix a fat interface?
> Group its methods by the clients that use them, extract each group into its own interface, and have classes implement only the interfaces they genuinely support.

---
[[lld-005-liskov-substitution-principle-lsp|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-007-dependency-inversion-principle-dip|Next →]]

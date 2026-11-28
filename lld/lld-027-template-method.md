---
course: Low-Level Design
module: 6
module_name: "Behavioural Design Patterns"
order: 27
title: "Template Method"
difficulty: Core
tags: [lld, lld-module-6]
status: todo
---
# Template Method

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 6: Behavioural Design Patterns</span>

> [!abstract] Concept
> The **Template Method** pattern defines the **skeleton of an algorithm in a base class** method and lets **subclasses override specific steps** without changing the overall order. The base class controls the flow ("don't call us, we'll call you" — the **Hollywood principle**).

## Key Points

- The template method is usually **non-virtual / final** so subclasses can't change the order.
- **Abstract steps:** must be implemented by subclasses.
- **Hooks:** steps with a default (often empty) implementation that subclasses may override.
- Removes duplicated code: the shared flow lives in one place.
- Uses **inheritance**, so the variation is fixed at compile time.
- Examples: data import pipelines (open, parse, validate, save), game turn loops, test frameworks (`setUp`, test, `tearDown`).

## Example

**Problem:** CSV and JSON report exporters share the same steps (fetch, format, write, notify) but format data differently.

```mermaid
classDiagram
    class ReportExporter {
        <<abstract>>
        +exportReport() final
        #fetchData() vector
        #format(data)* string
        #write(output)
        #shouldNotify() bool
    }
    class CsvExporter {
        #format(data) string
    }
    class JsonExporter {
        #format(data) string
        #shouldNotify() bool
    }
    ReportExporter <|-- CsvExporter
    ReportExporter <|-- JsonExporter
```

```cpp
#include <iostream>
#include <string>
#include <vector>
using namespace std;

class ReportExporter {
public:
    // the template method: fixed order of steps
    void exportReport() {
        auto data = fetchData();
        string out = format(data);
        write(out);
        if (shouldNotify()) cout << "  -> notified admins" << endl;
    }
    virtual ~ReportExporter() = default;
protected:
    vector<int> fetchData() { return {10, 20, 30}; }
    virtual string format(const vector<int>& d) = 0;           // abstract step
    void write(const string& s) { cout << s << endl; }
    virtual bool shouldNotify() { return false; }               // hook
};

class CsvExporter : public ReportExporter {
protected:
    string format(const vector<int>& d) override {
        string s;
        for (size_t i = 0; i < d.size(); i++) s += (i ? "," : "") + to_string(d[i]);
        return s;
    }
};

class JsonExporter : public ReportExporter {
protected:
    string format(const vector<int>& d) override {
        string s = "[";
        for (size_t i = 0; i < d.size(); i++) s += (i ? ", " : "") + to_string(d[i]);
        return s + "]";
    }
    bool shouldNotify() override { return true; }
};

int main() {
    CsvExporter csv;  csv.exportReport();
    JsonExporter json; json.exportReport();
}
```

**When to use:** several classes share an algorithm's structure and differ in a few steps. **Pitfalls:** deep inheritance hierarchies; subclasses can only vary the steps the base class anticipated.

## Interview Questions

> [!question]- What is a hook in the Template Method pattern?
> An optional step with a default implementation (often empty or returning a default) that subclasses may override to customise the algorithm at that point, unlike abstract steps which they must implement.

> [!question]- Template Method vs Strategy?
> Template Method varies parts of an algorithm through inheritance (compile-time, subclass overrides steps). Strategy varies the whole algorithm through composition (run-time, swap the strategy object). Strategy is preferred when behaviour must change at run time.

> [!question]- What is the Hollywood principle?
> "Don't call us, we'll call you": high-level components (the base class's template method) call low-level ones (subclass steps), never the other way round, keeping control of the flow in one place.

---
[[lld-026-command-pattern|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-028-state-pattern|Next →]]

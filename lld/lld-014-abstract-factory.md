---
course: Low-Level Design
module: 4
module_name: "Creational Design Patterns"
order: 14
title: "Abstract Factory"
difficulty: Core
tags: [lld, lld-module-4]
status: todo
---
# Abstract Factory

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 4: Creational Design Patterns</span>

> [!abstract] Concept
> **Abstract Factory** provides an interface for creating **families of related objects** without specifying their concrete classes. One concrete factory produces a matching set (e.g. all **dark-theme** widgets or all **light-theme** widgets), so the client can never accidentally mix products from different families.

## Key Points

- Participants: **AbstractFactory** (one create method per product type), **ConcreteFactory** per family, **AbstractProduct** per product type, **ConcreteProducts**.
- The client is configured with one factory and only talks to abstract interfaces.
- Guarantees **consistency**: products from one factory are designed to work together.
- Switching families = swapping one factory object (often chosen once, at startup).
- Adding a new **family** is easy (new factory); adding a new **product type** is hard (every factory must change).
- Often implemented with Factory Methods inside, and the concrete factory is frequently a Singleton.

## Example

**Problem:** a UI toolkit must render either a whole light theme or a whole dark theme, never a light button next to a dark checkbox.

```mermaid
classDiagram
    class UIFactory {
        <<interface>>
        +createButton() Button
        +createCheckbox() Checkbox
    }
    class LightFactory
    class DarkFactory
    UIFactory <|.. LightFactory
    UIFactory <|.. DarkFactory
    class Button {
        <<interface>>
        +render() string
    }
    class Checkbox {
        <<interface>>
        +render() string
    }
    Button <|.. LightButton
    Button <|.. DarkButton
    Checkbox <|.. LightCheckbox
    Checkbox <|.. DarkCheckbox
    LightFactory ..> LightButton : creates
    LightFactory ..> LightCheckbox : creates
    DarkFactory ..> DarkButton : creates
    DarkFactory ..> DarkCheckbox : creates
```

```cpp
#include <iostream>
#include <memory>
#include <string>

struct Button   { virtual ~Button() = default;   virtual std::string render() const = 0; };
struct Checkbox { virtual ~Checkbox() = default; virtual std::string render() const = 0; };

struct LightButton   : Button   { std::string render() const override { return "[ OK ] on white"; } };
struct LightCheckbox : Checkbox { std::string render() const override { return "[x] on white"; } };
struct DarkButton    : Button   { std::string render() const override { return "[ OK ] on black"; } };
struct DarkCheckbox  : Checkbox { std::string render() const override { return "[x] on black"; } };

struct UIFactory {
    virtual ~UIFactory() = default;
    virtual std::unique_ptr<Button> createButton() const = 0;
    virtual std::unique_ptr<Checkbox> createCheckbox() const = 0;
};
struct LightFactory : UIFactory {
    std::unique_ptr<Button> createButton() const override { return std::make_unique<LightButton>(); }
    std::unique_ptr<Checkbox> createCheckbox() const override { return std::make_unique<LightCheckbox>(); }
};
struct DarkFactory : UIFactory {
    std::unique_ptr<Button> createButton() const override { return std::make_unique<DarkButton>(); }
    std::unique_ptr<Checkbox> createCheckbox() const override { return std::make_unique<DarkCheckbox>(); }
};

// Client code only sees the abstract interfaces.
void renderSettingsPage(const UIFactory& ui) {
    std::cout << ui.createButton()->render() << " | " << ui.createCheckbox()->render() << "\n";
}

int main() {
    bool darkMode = true;  // decided once, e.g. from user settings
    std::unique_ptr<UIFactory> ui = darkMode ? std::unique_ptr<UIFactory>(std::make_unique<DarkFactory>())
                                             : std::unique_ptr<UIFactory>(std::make_unique<LightFactory>());
    renderSettingsPage(*ui);
    renderSettingsPage(LightFactory());
}
```

**When to use:** several product types must come from the same family (themes, database drivers, cross-platform widgets). **Pitfalls:** adding a new product type forces changes to every factory; it's heavy if there's only one family.

## Interview Questions

> [!question]- What problem does Abstract Factory solve?
> Creating families of related objects that must be used together, without the client depending on concrete classes, and guaranteeing products from different families are never mixed.

> [!question]- What is the main drawback of Abstract Factory?
> Adding a new kind of product requires changing the abstract factory interface and every concrete factory. It's easy to add families, hard to add product types.

> [!question]- Give a real-world example of Abstract Factory.
> Cross-platform UI toolkits (a WindowsFactory and a MacFactory producing buttons, menus and scrollbars), or a database access layer where a PostgresFactory and a MySQLFactory produce matching connection, command and transaction objects.

---
[[lld-013-builder-pattern|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-015-prototype-pattern|Next →]]

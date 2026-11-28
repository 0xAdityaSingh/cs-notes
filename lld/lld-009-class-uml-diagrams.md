---
course: Low-Level Design
module: 3
module_name: "UML"
order: 9
title: "Class UML diagrams"
difficulty: Core
tags: [lld, lld-module-3]
status: todo
---
# Class UML diagrams

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 3: UML</span>

> [!abstract] Concept
> A **class diagram** shows a system's **classes**, their **attributes** and **methods**, and the **relationships** between them. Each class is a box with three compartments: name, attributes, operations. Relationships are drawn with distinct arrow types, and **multiplicities** show how many objects take part.

## Key Points

- **Visibility:** `+` public, `-` private, `#` protected, `~` package/internal.
- **Association** (solid line / arrow): one class uses or knows another long-term (Teacher → Course).
- **Aggregation** (hollow diamond): whole–part where parts can live independently (Team ◇— Player).
- **Composition** (filled diamond): whole owns parts; parts die with the whole (House ◆— Room).
- **Inheritance / generalization** (hollow triangle, solid line): is-a (Dog → Animal).
- **Realization** (hollow triangle, dashed line): a class implements an interface.
- **Dependency** (dashed arrow): temporary use, e.g. a method parameter. **Multiplicity:** `1`, `0..1`, `*`, `1..*` at the line ends.

## Example

All the relationship types in one diagram:

```mermaid
classDiagram
    class Animal {
        <<abstract>>
        #name: string
        +speak()* string
    }
    class Dog {
        +speak() string
    }
    class Pet {
        <<interface>>
        +play()
    }
    class Owner {
        -name: string
        +feed(food: Food)
    }
    class Food
    class House
    class Room
    class Team
    class Player
    Animal <|-- Dog : inheritance
    Pet <|.. Dog : realization
    Owner "1" --> "0..*" Dog : association
    Owner ..> Food : dependency
    House "1" *-- "1..*" Room : composition
    Team "1" o-- "*" Player : aggregation
```

How the relationships map to C++:

```cpp
#include <memory>
#include <string>
#include <vector>

class Food {};
class Room {};
class Player {};

class Pet { public: virtual ~Pet() = default; virtual void play() = 0; };    // interface

class Animal {                                     // abstract base
public:
    virtual ~Animal() = default;
    virtual std::string speak() const = 0;
protected:
    std::string name;                              // # protected
};

class Dog : public Animal, public Pet {            // inheritance + realization
public:
    std::string speak() const override { return "woof"; }
    void play() override {}
};

class Owner {
public:
    void adopt(std::shared_ptr<Dog> d) { dogs_.push_back(std::move(d)); }  // association
    void feed(const Food&) {}                      // dependency: only used in a method
private:
    std::string name_;                             // - private
    std::vector<std::shared_ptr<Dog>> dogs_;
};

class House {
    std::vector<Room> rooms_;                      // composition: rooms live and die with the house
};

class Team {
    std::vector<Player*> players_;                 // aggregation: players exist independently
};
```

## Interview Questions

> [!question]- What is the difference between aggregation and composition?
> Both are whole–part relationships. In aggregation (hollow diamond) the parts can exist independently of the whole, like players in a team. In composition (filled diamond) the whole owns the parts' lifetime, like rooms in a house.

> [!question]- How is realization different from inheritance in a class diagram?
> Inheritance (solid line, hollow triangle) means a class extends another class. Realization (dashed line, hollow triangle) means a class implements an interface's contract.

> [!question]- What do the visibility symbols +, -, # and ~ mean?
> + public, - private, # protected, ~ package-private (internal).

---
[[lld-008-unified-modeling-language-uml|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-010-introduction-to-design-patterns|Next →]]

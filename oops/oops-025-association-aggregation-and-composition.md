---
course: OOPs
kind: lesson
module: 4
module_name: "Relationships and Object Behaviour"
order: 25
title: "Association, Aggregation, and Composition"
difficulty: Core
tags: [oops, oops-module-4]
status: todo
---
# Association, Aggregation, and Composition

<span class="badge core">Core</span> <span class="badge topic">OOPs</span> <span class="badge topic">Module 4: Relationships and Object Behaviour</span>

> [!abstract] Concept
> Objects rarely work alone; they're connected. **Association** is the general "uses / knows about" link between two independent objects. **Aggregation** is a weak **has-a**: the whole holds parts that can exist without it (a team and its players). **Composition** is a strong **has-a**: the whole **creates and owns** its parts, and they live and die with it (a car and its engine).

## Key Points

- **Association:** two objects linked, neither owns the other (driver ↔ car, teacher ↔ student). Can be one-way or two-way.
- **Aggregation:** whole–part, but parts are created outside and passed in; they survive the whole being destroyed.
- **Composition:** whole–part with **ownership**; the whole creates the parts, and destroying the whole destroys them.
- UML: association = plain line/arrow, aggregation = **hollow diamond** on the whole, composition = **filled diamond** on the whole.
- In Java, "destroyed" means the parts become unreachable and are garbage collected. In C++ composition is usually a **member by value** or a `unique_ptr`; aggregation is a raw/`shared_ptr` reference.
- **Prefer composition over inheritance** for reuse: it's flexible (swap parts at runtime) and avoids fragile base classes.

## Example

```mermaid
classDiagram
    Car *-- Engine : composition
    Team o-- Player : aggregation
    Driver --> Car : association
    class Car {
        -Engine engine
        +horsepower() int
    }
    class Team {
        -List~Player~ players
        +add(Player p)
    }
    class Driver {
        +drive(Car car)
    }
```

**Java**

```java
import java.util.ArrayList;
import java.util.List;

class Engine {
    private final int hp;
    Engine(int hp) { this.hp = hp; }
    int getHp() { return hp; }
}

class Car {                       // composition: Car creates and owns its Engine
    private final Engine engine;
    Car(int hp) { this.engine = new Engine(hp); }
    int horsepower() { return engine.getHp(); }
}

class Player {
    private final String name;
    Player(String name) { this.name = name; }
    String getName() { return name; }
}

class Team {                      // aggregation: Team holds Players it did not create
    private final List<Player> players = new ArrayList<>();
    void add(Player p) { players.add(p); }
}

class Driver {                    // association: Driver uses a Car, neither owns the other
    void drive(Car car) { System.out.println("Driving a " + car.horsepower() + " hp car"); }
}

public class Main {
    public static void main(String[] args) {
        Car car = new Car(150);
        new Driver().drive(car);

        Player a = new Player("Asha");
        Team team = new Team();
        team.add(a);
        team = null;                                   // team gone, player still alive
        System.out.println(a.getName() + " still exists");
    }
}
```

**C++**

```cpp
#include <iostream>
#include <memory>
#include <string>
#include <utility>
#include <vector>

class Engine {
    int hp;
public:
    explicit Engine(int hp) : hp(hp) {}
    int getHp() const { return hp; }
};

class Car {                        // composition: Engine is a member, destroyed with the Car
    Engine engine;
public:
    explicit Car(int hp) : engine(hp) {}
    int horsepower() const { return engine.getHp(); }
};

class Player {
    std::string name;
public:
    explicit Player(std::string n) : name(std::move(n)) {}
    const std::string& getName() const { return name; }
};

class Team {                       // aggregation: shares Players created elsewhere
    std::vector<std::shared_ptr<Player>> players;
public:
    void add(std::shared_ptr<Player> p) { players.push_back(std::move(p)); }
};

class Driver {                     // association: uses a Car it doesn't own
public:
    void drive(const Car& car) const { std::cout << "Driving a " << car.horsepower() << " hp car\n"; }
};

int main() {
    Car car(150);
    Driver().drive(car);

    auto a = std::make_shared<Player>("Asha");
    {
        Team team;
        team.add(a);
    }                              // team destroyed, player still alive
    std::cout << a->getName() << " still exists\n";
}
```

Output (both):
```text
Driving a 150 hp car
Asha still exists
```

## Interview Questions

> [!question]- Aggregation vs composition?
> Both are has-a relationships. In aggregation the parts exist independently and are usually passed in from outside (a department and its professors). In composition the whole creates and owns the parts, and they can't outlive it (a house and its rooms).

> [!question]- How do you tell association from aggregation?
> Association is any link where objects use each other without a whole–part meaning (a driver drives a car). Aggregation adds a whole–part meaning (a team is made of players), but without ownership of lifetime.

> [!question]- How is composition implemented in Java vs C++?
> In Java the owner creates the part with `new` inside its constructor and never exposes it, so when the owner becomes unreachable the part does too. In C++ the part is a member by value (or a `std::unique_ptr`), so its destructor runs automatically when the owner is destroyed.

---
[[oops-024-practice-inner-classes|← Prev]] · [[00-oops-index|OOPs]] · [[oops-026-practice-composition|Next →]]

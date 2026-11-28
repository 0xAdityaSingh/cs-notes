---
course: Low-Level Design
module: 6
module_name: "Behavioural Design Patterns"
order: 32
title: "Memento Pattern"
difficulty: Core
tags: [lld, lld-module-6]
status: todo
---
# Memento Pattern

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 6: Behavioural Design Patterns</span>

> [!abstract] Concept
> The **Memento** pattern **captures an object's internal state as a snapshot** so it can be **restored later**, without exposing the object's internals to whoever stores the snapshot. It's the standard way to implement undo, checkpoints and save games.

## Key Points

- Participants: **Originator** (creates and restores mementos), **Memento** (opaque snapshot), **Caretaker** (stores mementos, never inspects them).
- Preserves **encapsulation**: only the originator reads the memento's contents.
- Undo = caretaker pops the last memento and asks the originator to restore it.
- Memento (store whole state) vs Command undo (store the inverse action): Memento is simpler, Command uses less memory.
- Pitfall: snapshots of large state are **expensive in memory**; limit history or store diffs.
- Mementos should be **immutable**.

## Example

**Problem:** a game must save checkpoints and roll the player back on death, without the save system knowing the player's fields.

```mermaid
classDiagram
    class Player {
        -level int
        -health int
        -position string
        +save() Memento
        +restore(Memento)
    }
    class Memento {
        -level int
        -health int
        -position string
    }
    class SaveManager {
        -checkpoints stack~Memento~
        +checkpoint(Player)
        +rollback(Player)
    }
    Player ..> Memento : creates
    SaveManager o-- Memento : stores
```

```cpp
#include <iostream>
#include <stack>
#include <string>
using namespace std;

class Player {
    int level = 1, health = 100;
    string position = "start";
public:
    class Memento {                  // only Player can read it
        friend class Player;
        int level, health; string position;
        Memento(int l, int h, string p) : level(l), health(h), position(move(p)) {}
    };
    Memento save() const { return Memento(level, health, position); }
    void restore(const Memento& m) { level = m.level; health = m.health; position = m.position; }
    void play(int dl, int dh, const string& pos) { level += dl; health += dh; position = pos; }
    void show() const { cout << "level " << level << ", hp " << health << ", at " << position << endl; }
};

class SaveManager {
    stack<Player::Memento> checkpoints;
public:
    void checkpoint(const Player& p) { checkpoints.push(p.save()); }
    void rollback(Player& p) {
        if (checkpoints.empty()) return;
        p.restore(checkpoints.top());
        checkpoints.pop();
    }
};

int main() {
    Player hero;
    SaveManager saves;
    hero.play(1, -10, "forest");  hero.show();
    saves.checkpoint(hero);
    hero.play(1, -95, "dragon lair"); hero.show();
    saves.rollback(hero);         hero.show();   // back to the forest checkpoint
}
```

**When to use:** undo, checkpoints, transactions that may need rollback. **Pitfalls:** memory cost of many large snapshots; restoring must keep invariants consistent.

## Interview Questions

> [!question]- What are the three roles in the Memento pattern?
> Originator (the object whose state is saved; creates and restores mementos), Memento (the opaque snapshot), and Caretaker (keeps mementos, e.g. an undo stack, but never inspects or changes them).

> [!question]- How does Memento preserve encapsulation?
> The memento's state is accessible only to the originator (e.g. private fields with a friend declaration or a nested class), so the caretaker can store and return snapshots without seeing or depending on the originator's internals.

> [!question]- Memento vs Command for undo?
> Memento saves the full (or partial) state before a change and restores it, which is simple and general but memory-heavy. Command saves just enough to reverse each action, which is lighter but each command must implement a correct undo.

---
[[lld-031-mediator-pattern|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-033-multithreading-and-concurrency|Next →]]

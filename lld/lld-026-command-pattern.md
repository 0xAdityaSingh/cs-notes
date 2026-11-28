---
course: Low-Level Design
module: 6
module_name: "Behavioural Design Patterns"
order: 26
title: "Command Pattern"
difficulty: Core
tags: [lld, lld-module-6]
status: todo
---
# Command Pattern

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 6: Behavioural Design Patterns</span>

> [!abstract] Concept
> The **Command** pattern turns a **request into an object**. The object packages the action, its receiver and its parameters, so requests can be **queued, logged, scheduled, retried and undone**. The **invoker** (button, remote, job queue) just calls `execute()` without knowing what happens.

## Key Points

- Participants: **Command** (`execute`, `undo`), **ConcreteCommand**, **Receiver** (does the real work), **Invoker** (triggers commands), **Client** (wires them up).
- Decouples the object that **issues** a request from the one that **performs** it.
- **Undo/redo:** keep executed commands on a history stack; `undo()` reverses each one.
- **Macro commands:** a command that runs a list of commands (Composite).
- Enables job queues, transactional logs and replay (event sourcing).
- Pitfall: undo needs enough saved state to reverse the action; some actions can't be undone.

## Example

**Problem:** a text editor needs undo/redo, and buttons and keyboard shortcuts should trigger the same actions.

```mermaid
classDiagram
    class Command {
        <<interface>>
        +execute()
        +undo()
    }
    class InsertText {
        -doc Document
        -text string
        +execute()
        +undo()
    }
    class Document {
        -content string
        +insert(text)
        +erase(count)
    }
    class Editor {
        -history stack~Command~
        -redoStack stack~Command~
        +run(Command)
        +undo()
        +redo()
    }
    Command <|.. InsertText
    InsertText --> Document : receiver
    Editor o-- Command : invoker
```

```cpp
#include <iostream>
#include <memory>
#include <stack>
#include <string>
using namespace std;

class Document {
public:
    string content;
    void insert(const string& t) { content += t; }
    void erase(size_t n) { content.erase(content.size() - n); }
};

class Command {
public:
    virtual void execute() = 0;
    virtual void undo() = 0;
    virtual ~Command() = default;
};

class InsertText : public Command {
    Document& doc; string text;
public:
    InsertText(Document& d, string t) : doc(d), text(move(t)) {}
    void execute() override { doc.insert(text); }
    void undo() override { doc.erase(text.size()); }
};

class Editor {
    stack<unique_ptr<Command>> history, redoStack;
public:
    void run(unique_ptr<Command> c) {
        c->execute();
        history.push(move(c));
        redoStack = {};                 // a new action clears redo
    }
    void undo() {
        if (history.empty()) return;
        history.top()->undo();
        redoStack.push(move(history.top())); history.pop();
    }
    void redo() {
        if (redoStack.empty()) return;
        redoStack.top()->execute();
        history.push(move(redoStack.top())); redoStack.pop();
    }
};

int main() {
    Document doc;
    Editor ed;
    ed.run(make_unique<InsertText>(doc, "Hello"));
    ed.run(make_unique<InsertText>(doc, ", world"));
    cout << doc.content << endl;   // Hello, world
    ed.undo();
    cout << doc.content << endl;   // Hello
    ed.redo();
    cout << doc.content << endl;   // Hello, world
}
```

**When to use:** undo/redo, queues of work, remote controls/menus, audit logs. **Pitfalls:** class explosion for trivial actions (a lambda may do); memory grows with long histories.

## Interview Questions

> [!question]- How does the Command pattern support undo?
> Each command implements undo() that reverses its own execute(), saving whatever state it needs. The invoker keeps executed commands on a history stack; undo pops the top command and calls undo(), pushing it onto a redo stack.

> [!question]- What are the roles in the Command pattern?
> Command (interface), ConcreteCommand (binds an action to a receiver), Receiver (knows how to do the work), Invoker (asks the command to execute, e.g. a button), and Client (creates and configures commands).

> [!question]- Command vs Strategy?
> Both wrap behaviour in objects. A command represents a specific request (what to do, with its parameters and receiver), often stored and undone. A strategy represents an interchangeable way of doing one task (how to do it).

---
[[lld-025-strategy-pattern|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-027-template-method|Next →]]

---
course: Low-Level Design
module: 6
module_name: "Behavioural Design Patterns"
order: 23
title: "Iterator Pattern"
difficulty: Core
tags: [lld, lld-module-6]
status: todo
---
# Iterator Pattern

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 6: Behavioural Design Patterns</span>

> [!abstract] Concept
> The **Iterator** pattern gives a uniform way to **walk through the elements of a collection** without exposing how the collection stores them (array, linked list, tree, generated on the fly). The collection hands out an **iterator** object that knows the current position and how to move to the next element.

## Key Points

- Participants: **Iterator** (`hasNext()`, `next()`), **ConcreteIterator** (tracks position), **Aggregate** (`createIterator()`), **ConcreteAggregate**.
- Separates **traversal** from **storage**: the collection can change its internals without breaking callers.
- Several iterators can walk the same collection independently, each with its own position.
- Different traversal orders (in-order, reverse, filtered) are just different iterator classes.
- C++ STL iterators, Java `Iterator`, Python generators and range-based `for` are all this pattern.
- Pitfall: modifying the collection while iterating can **invalidate** the iterator.

## Example

**Problem:** a playlist stores songs internally, but callers should be able to loop over it without knowing (or depending on) that storage.

```mermaid
classDiagram
    class Iterator {
        <<interface>>
        +hasNext() bool
        +next() string
    }
    class Aggregate {
        <<interface>>
        +createIterator() Iterator
    }
    class Playlist {
        -songs vector~string~
        +add(song)
        +createIterator() Iterator
    }
    class PlaylistIterator {
        -playlist Playlist
        -index int
        +hasNext() bool
        +next() string
    }
    Aggregate <|.. Playlist
    Iterator <|.. PlaylistIterator
    Playlist ..> PlaylistIterator : creates
    PlaylistIterator --> Playlist : reads
```

```cpp
#include <iostream>
#include <memory>
#include <string>
#include <vector>
using namespace std;

class Iterator {
public:
    virtual bool hasNext() const = 0;
    virtual string next() = 0;
    virtual ~Iterator() = default;
};

class Playlist {
    vector<string> songs;
public:
    void add(const string& s) { songs.push_back(s); }
    size_t size() const { return songs.size(); }
    const string& at(size_t i) const { return songs[i]; }
    unique_ptr<Iterator> createIterator() const;
    unique_ptr<Iterator> createReverseIterator() const;
};

class ForwardIterator : public Iterator {
    const Playlist& p; size_t i = 0;
public:
    explicit ForwardIterator(const Playlist& pl) : p(pl) {}
    bool hasNext() const override { return i < p.size(); }
    string next() override { return p.at(i++); }
};

class ReverseIterator : public Iterator {
    const Playlist& p; size_t i;
public:
    explicit ReverseIterator(const Playlist& pl) : p(pl), i(pl.size()) {}
    bool hasNext() const override { return i > 0; }
    string next() override { return p.at(--i); }
};

unique_ptr<Iterator> Playlist::createIterator() const { return make_unique<ForwardIterator>(*this); }
unique_ptr<Iterator> Playlist::createReverseIterator() const { return make_unique<ReverseIterator>(*this); }

int main() {
    Playlist p;
    p.add("Song A"); p.add("Song B"); p.add("Song C");
    for (auto it = p.createIterator(); it->hasNext();) cout << it->next() << " | ";
    cout << endl;
    for (auto it = p.createReverseIterator(); it->hasNext();) cout << it->next() << " | ";
    cout << endl;
}
```

**When to use:** a collection with non-trivial internals, or several traversal orders. **Pitfalls:** don't build custom iterators for a plain `vector` (use its own); watch for invalidation when the collection is modified mid-loop.

## Interview Questions

> [!question]- What problem does the Iterator pattern solve?
> It lets clients traverse a collection's elements sequentially without knowing its internal representation, and allows multiple independent traversals and different traversal orders.

> [!question]- Internal vs external iterator?
> With an external iterator the client controls the loop (`hasNext`/`next`). With an internal iterator the collection drives the loop and calls a client callback for each element (e.g. `forEach(lambda)`). External is more flexible; internal is simpler to use.

> [!question]- What is iterator invalidation?
> When the underlying collection is modified (e.g. a `vector` reallocates on `push_back`), existing iterators may point to freed or shifted memory. Using them is undefined behaviour in C++; Java throws `ConcurrentModificationException`.

---
[[lld-022-flyweight-pattern|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-024-observer-pattern|Next →]]

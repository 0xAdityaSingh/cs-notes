---
number: 51
title: "LRU Cache"
difficulty: Pro
topics: [Stack & Queues, Design, Hashing]
tags: [dsa, stack-queues, design, hashing]
status: todo
---
# LRU Cache

<span class="badge pro">Pro</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Design</span> <span class="badge topic">Hashing</span>

> [!abstract] Problem
> Design a **Least Recently Used (LRU) cache** with a fixed `capacity`:
> - `get(key)`: return the value for `key`, or `-1` if it isn't present. Reading a key makes it the most recently used.
> - `put(key, value)`: insert or update `key`. If this makes the cache exceed its capacity, evict the **least recently used** key first.
>
> Both operations should run in **O(1)** average time.

## Examples

> [!example] Example 1
> **Input:** `capacity = 2`; `put(1,1)`, `put(2,2)`, `get(1)`, `put(3,3)`, `get(2)`, `put(4,4)`, `get(1)`, `get(3)`, `get(4)`
> **Output:** `1, -1, -1, 3, 4`
> **Explanation:** `put(3,3)` evicts key 2 (key 1 was just read); `put(4,4)` evicts key 1.

> [!example] Example 2
> **Input:** `capacity = 2`; `put(1,1)`, `put(2,2)`, `put(1,10)`, `put(3,3)`, `get(1)`, `get(2)`
> **Output:** `10, -1`
> **Explanation:** Updating key 1 also refreshes it, so key 2 is the one evicted.

> [!example] Example 3
> **Input:** `capacity = 1`; `put(2,1)`, `get(2)`, `put(3,2)`, `get(2)`, `get(3)`
> **Output:** `1, -1, 2`
> **Explanation:** With one slot, every new key evicts the previous one.

## Constraints

- `1 <= capacity <= 3000`
- `0 <= key <= 10^4`, `0 <= value <= 10^5`
- At most `2 * 10^5` calls to `get` and `put`.

## Hints

> [!tip]- Hint 1
> You need two things at once: find a key fast (a hash map) and know which key was used least recently (an ordering).

> [!tip]- Hint 2
> Keep keys in a **doubly linked list** ordered by recency and store each key's list node in a **hash map**. Moving a node to the front or removing the tail is O(1).

## Brute Force

> [!note]- Pseudo Code
> ```
> store entries in an array, most recent at the back
> get(key):
>     scan the array for key; if missing return -1
>     move that entry to the back, return its value
> put(key, value):
>     scan for key; if found, update value and move it to the back
>     else:
>         if array is full: remove the front entry (least recent)
>         append (key, value)
> ```

> [!info] Complexity
> **Time:** `O(capacity) per operation` · **Space:** `O(capacity)`

> [!warning]- C++ Code
> ```cpp
> class LRUCache {
>     int cap;
>     vector<pair<int, int>> items;  // front = least recently used
> public:
>     LRUCache(int capacity) : cap(capacity) {}
>     int get(int key) {
>         for (size_t i = 0; i < items.size(); i++)
>             if (items[i].first == key) {
>                 auto e = items[i];
>                 items.erase(items.begin() + i);  // O(n) shift
>                 items.push_back(e);
>                 return e.second;
>             }
>         return -1;
>     }
>     void put(int key, int value) {
>         for (size_t i = 0; i < items.size(); i++)
>             if (items[i].first == key) { items.erase(items.begin() + i); break; }
>         if ((int)items.size() == cap) items.erase(items.begin());
>         items.push_back({key, value});
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> order = doubly linked list of (key, value), front = most recent
> pos = hash map key -> node in order
> get(key):
>     if key not in pos: return -1
>     move pos[key] to the front, return its value
> put(key, value):
>     if key in pos: update value, move node to front, return
>     if size == capacity: erase the back node and its map entry
>     insert (key, value) at the front, pos[key] = that node
> ```

> [!info] Complexity
> **Time:** `O(1) average per operation` · **Space:** `O(capacity)`

> [!success]- C++ Code
> ```cpp
> class LRUCache {
>     int cap;
>     list<pair<int, int>> order;                          // front = most recently used
>     unordered_map<int, list<pair<int, int>>::iterator> pos;
> public:
>     LRUCache(int capacity) : cap(capacity) {}
>     int get(int key) {
>         auto it = pos.find(key);
>         if (it == pos.end()) return -1;
>         order.splice(order.begin(), order, it->second);  // O(1) move to front
>         return it->second->second;
>     }
>     void put(int key, int value) {
>         auto it = pos.find(key);
>         if (it != pos.end()) {
>             it->second->second = value;
>             order.splice(order.begin(), order, it->second);
>             return;
>         }
>         if ((int)order.size() == cap) {
>             pos.erase(order.back().first);
>             order.pop_back();
>         }
>         order.push_front({key, value});
>         pos[key] = order.begin();
>     }
> };
> ```

---
[[050-best-time-to-buy-and-sell-stock|← Prev]] · [[00-index|All Problems]] · [[052-valid-anagram|Next →]]

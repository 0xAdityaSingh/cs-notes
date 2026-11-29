---
number: 245
title: "LFU Cache"
difficulty: Pro
topics: [Stack & Queues, Design, Hashing]
tags: [dsa, stack-queues, design, hashing]
status: todo
---
# LFU Cache

<span class="badge pro">Pro</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Design</span> <span class="badge topic">Hashing</span>

> [!abstract] Problem
> Design a **Least Frequently Used (LFU) cache** with a fixed `capacity`:
> - `get(key)`: return the value for `key`, or `-1` if it isn't present. A successful `get` increases the key's use count.
> - `put(key, value)`: insert or update `key` (an update also counts as a use). When the cache is full and a new key arrives, first evict the key with the **lowest use count**; break ties by evicting the **least recently used** of those.
>
> Both operations should run in **O(1)** average time.

## Examples

> [!example] Example 1
> **Input:** `capacity = 2`; `put(1,1)`, `put(2,2)`, `get(1)`, `put(3,3)`, `get(2)`, `get(3)`, `put(4,4)`, `get(1)`, `get(3)`, `get(4)`
> **Output:** `1, -1, 3, -1, 3, 4`
> **Explanation:** `put(3,3)` evicts key 2 (used once vs key 1's twice). Later keys 1 and 3 both have count 2, so `put(4,4)` evicts the least recent of them, key 1.

> [!example] Example 2
> **Input:** `capacity = 1`; `put(2,1)`, `get(2)`, `put(3,2)`, `get(2)`, `get(3)`
> **Output:** `1, -1, 2`
> **Explanation:** With one slot, the old key is always evicted.

> [!example] Example 3
> **Input:** `capacity = 0`; `put(0,0)`, `get(0)`
> **Output:** `-1`
> **Explanation:** A zero-capacity cache stores nothing.

## Constraints

- `0 <= capacity <= 10^4`
- `0 <= key <= 10^5`, `0 <= value <= 10^9`
- At most `2 * 10^5` calls to `get` and `put`.

## Hints

> [!tip]- Hint 1
> Storing each key's value, count and last-used time works, but finding the eviction victim then needs a scan of every key.

> [!tip]- Hint 2
> Group keys by count: a map **count → list of keys** (most recent at the front) plus each key's list position, and track the current **minimum count**. Eviction takes the back of the min-count list.

## Brute Force

> [!note]- Pseudo Code
> ```
> entries = map key -> (value, count, lastUsed), clock = 0
> get(key):
>     if missing: return -1
>     count += 1, lastUsed = ++clock, return value
> put(key, value):
>     if capacity == 0: return
>     if key present: update value, count += 1, lastUsed = ++clock, return
>     if full: scan all entries, erase the one with smallest (count, lastUsed)
>     insert (value, 1, ++clock)
> ```

> [!info] Complexity
> **Time:** `get O(1), put O(capacity)` · **Space:** `O(capacity)`

> [!warning]- C++ Code
> ```cpp
> class LFUCache {
>     struct Entry { int value, count; long long lastUsed; };
>     int cap;
>     long long clock = 0;
>     unordered_map<int, Entry> entries;
> public:
>     LFUCache(int capacity) : cap(capacity) {}
>     int get(int key) {
>         auto it = entries.find(key);
>         if (it == entries.end()) return -1;
>         it->second.count++;
>         it->second.lastUsed = ++clock;
>         return it->second.value;
>     }
>     void put(int key, int value) {
>         if (cap == 0) return;
>         auto it = entries.find(key);
>         if (it != entries.end()) {
>             it->second.value = value; it->second.count++; it->second.lastUsed = ++clock;
>             return;
>         }
>         if ((int)entries.size() == cap) {
>             auto victim = entries.begin();
>             for (auto e = entries.begin(); e != entries.end(); ++e)   // full scan for the victim
>                 if (make_pair(e->second.count, e->second.lastUsed) < make_pair(victim->second.count, victim->second.lastUsed))
>                     victim = e;
>             entries.erase(victim);
>         }
>         entries[key] = {value, 1, ++clock};
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> val[key] = (value, count), where[key] = position in byCount[count]
> byCount = map count -> list of keys, most recent at the front
> minCount = smallest count with a non-empty list
> touch(key): move key from byCount[c] to the front of byCount[c + 1]
>             if byCount[c] became empty and c == minCount: minCount += 1
> get(key): if missing return -1; touch(key); return value
> put(key, value):
>     if capacity == 0: return
>     if present: update value, touch(key), return
>     if full: evict the back of byCount[minCount]
>     insert key with count 1 at the front of byCount[1], minCount = 1
> ```

> [!info] Complexity
> **Time:** `O(1) average per operation` · **Space:** `O(capacity)`

> [!success]- C++ Code
> ```cpp
> class LFUCache {
>     int cap, minCount = 0;
>     unordered_map<int, pair<int, int>> val;                 // key -> {value, count}
>     unordered_map<int, list<int>> byCount;                  // count -> keys, most recent first
>     unordered_map<int, list<int>::iterator> where;          // key -> position in its list
>     void touch(int key) {
>         int c = val[key].second++;
>         byCount[c].erase(where[key]);
>         if (byCount[c].empty() && c == minCount) minCount++;
>         byCount[c + 1].push_front(key);
>         where[key] = byCount[c + 1].begin();
>     }
> public:
>     LFUCache(int capacity) : cap(capacity) {}
>     int get(int key) {
>         if (!val.count(key)) return -1;
>         touch(key);
>         return val[key].first;
>     }
>     void put(int key, int value) {
>         if (cap == 0) return;
>         if (val.count(key)) { val[key].first = value; touch(key); return; }
>         if ((int)val.size() == cap) {
>             int victim = byCount[minCount].back();          // least frequent, least recent
>             byCount[minCount].pop_back();
>             val.erase(victim); where.erase(victim);
>         }
>         val[key] = {value, 1};
>         byCount[1].push_front(key);
>         where[key] = byCount[1].begin();
>         minCount = 1;
>     }
> };
> ```

---
[[244-celebrity-problem|← Prev]] · [[00-index|All Problems]] · [[246-swim-in-rising-water|Next →]]

---
number: 259
title: "Design Hit Counter"
difficulty: Core
topics: [Stack & Queues, Design]
tags: [dsa, stack-queues, design]
status: todo
---
# Design Hit Counter

<span class="badge core">Core</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Design</span>

> [!abstract] Problem
> Design a hit counter for the **past 5 minutes** (300 seconds):
> - `hit(timestamp)`: record a hit at `timestamp` (in seconds). Several hits can share a timestamp.
> - `getHits(timestamp)`: return the number of hits in the window `(timestamp − 300, timestamp]`.
>
> Calls arrive in **non-decreasing** timestamp order.

## Examples

> [!example] Example 1
> **Input:** `hit(1)`, `hit(2)`, `hit(3)`, `getHits(4)`, `hit(300)`, `getHits(300)`, `getHits(301)`
> **Output:** `3`, `4`, `3`
> **Explanation:** At 301 the hit from second 1 is more than 300 seconds old.

> [!example] Example 2
> **Input:** `hit(1)`, `hit(1)`, `getHits(1)`
> **Output:** `2`
> **Explanation:** Two hits at the same second both count.

> [!example] Example 3
> **Input:** `getHits(10)`
> **Output:** `0`
> **Explanation:** No hits recorded yet.

## Constraints

- `1 <= timestamp <= 2 * 10^9`
- Timestamps are non-decreasing.
- At most 300 calls in the follow-up scale test, but design for many hits per second.

## Hints

> [!tip]- Hint 1
> Storing every hit in a list and counting the recent ones works, but the list grows forever.

> [!tip]- Hint 2
> Because timestamps only increase, keep a **queue** of `(time, count)` and pop from the front everything at or before `timestamp − 300`. Track a running total so `getHits` is just that total.

## Brute Force

> [!note]- Pseudo Code
> ```
> hits = list of timestamps
> hit(t): hits.append(t)
> getHits(t): count x in hits with x > t - 300
> ```

> [!info] Complexity
> **Time:** `getHits O(total hits)` · **Space:** `O(total hits)`

> [!warning]- C++ Code
> ```cpp
> class HitCounter {
>     vector<int> hits;                      // never shrinks
> public:
>     void hit(int timestamp) { hits.push_back(timestamp); }
>     int getHits(int timestamp) {
>         int c = 0;
>         for (int t : hits) if (t > timestamp - 300) c++;
>         return c;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> q = queue of (time, count), total = 0
> evict(t): while q not empty and q.front.time <= t - 300:
>               total -= q.front.count; q.pop_front()
> hit(t): evict(t)
>         if q.back.time == t: q.back.count += 1 else q.push((t, 1))
>         total += 1
> getHits(t): evict(t); return total
> ```

> [!info] Complexity
> **Time:** `amortised O(1)` · **Space:** `O(300) distinct seconds kept`

> [!success]- C++ Code
> ```cpp
> class HitCounter {
>     deque<pair<int, int>> q;   // {timestamp, hits at that second}, oldest at the front
>     int total = 0;
>     void evict(int t) {
>         while (!q.empty() && q.front().first <= t - 300) { total -= q.front().second; q.pop_front(); }
>     }
> public:
>     void hit(int timestamp) {
>         evict(timestamp);
>         if (!q.empty() && q.back().first == timestamp) q.back().second++;  // group same-second hits
>         else q.push_back({timestamp, 1});
>         total++;
>     }
>     int getHits(int timestamp) { evict(timestamp); return total; }
> };
> ```

---
[[258-candy|← Prev]] · [[00-index|All Problems]] · [[260-delete-the-middle-node-in-ll|Next →]]

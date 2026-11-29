---
number: 85
title: "Asteroid Collision"
difficulty: Core
topics: [Stack & Queues]
tags: [dsa, stack-queues]
status: todo
---
# Asteroid Collision

<span class="badge core">Core</span> <span class="badge topic">Stack & Queues</span>

> [!abstract] Problem
> `asteroids` lists asteroids in a row. The absolute value is the size; the sign is the direction (positive = right, negative = left). All move at the same speed.
>
> When a right-moving asteroid meets a left-moving one, the **smaller explodes**; if they're equal, **both explode**. Asteroids moving the same direction never meet. Return the state after all collisions.

## Examples

> [!example] Example 1
> **Input:** `asteroids = [5, 10, -5]`
> **Output:** `[5, 10]`
> **Explanation:** `10` and `-5` collide; `-5` explodes.

> [!example] Example 2
> **Input:** `asteroids = [8, -8]`
> **Output:** `[]`
> **Explanation:** Equal sizes: both explode.

> [!example] Example 3
> **Input:** `asteroids = [10, 2, -5]`
> **Output:** `[10]`
> **Explanation:** `-5` destroys `2`, then `10` destroys `-5`.

## Constraints

- `2 <= asteroids.length <= 10^4`
- `-1000 <= asteroids[i] <= 1000`
- `asteroids[i] != 0`

## Hints

> [!tip]- Hint 1
> A collision only happens between a positive asteroid immediately followed by a negative one. You could repeatedly find and resolve such a pair until none is left.

> [!tip]- Hint 2
> Scan left to right with a **stack** of survivors. A left-moving asteroid keeps destroying smaller right-moving asteroids on top of the stack until it dies, meets an equal one, or the top is no longer moving right.

## Brute Force

> [!note]- Pseudo Code
> ```
> loop:
>     find the first i with a[i] > 0 and a[i+1] < 0
>     if none: break
>     remove the smaller of the two (both if equal)
> return a
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> asteroidCollision(vector<int>& asteroids) {
>         vector<int> a = asteroids;
>         while (true) {
>             int i = 0;
>             while (i + 1 < (int)a.size() && !(a[i] > 0 && a[i + 1] < 0)) i++;
>             if (i + 1 >= (int)a.size()) break;          // no colliding pair left
>             int l = a[i], r = -a[i + 1];
>             if (l > r) a.erase(a.begin() + i + 1);
>             else if (l < r) a.erase(a.begin() + i);
>             else a.erase(a.begin() + i, a.begin() + i + 2);
>         }
>         return a;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> st = empty stack
> for x in asteroids:
>     alive = true
>     while alive and x < 0 and st not empty and st.top > 0:
>         if st.top < -x: st.pop()            // top explodes, keep checking
>         else:
>             if st.top == -x: st.pop()       // both explode
>             alive = false
>     if alive: st.push(x)
> return st
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> asteroidCollision(vector<int>& asteroids) {
>         vector<int> st;  // survivors, used as a stack
>         for (int x : asteroids) {
>             bool alive = true;
>             while (alive && x < 0 && !st.empty() && st.back() > 0) {
>                 if (st.back() < -x) st.pop_back();          // top explodes
>                 else {
>                     if (st.back() == -x) st.pop_back();     // equal: both explode
>                     alive = false;
>                 }
>             }
>             if (alive) st.push_back(x);
>         }
>         return st;
>     }
> };
> ```

---
[[084-subset-sum-equals-to-target|← Prev]] · [[00-index|All Problems]] · [[086-partition-equal-subset-sum|Next →]]

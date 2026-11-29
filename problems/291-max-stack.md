---
number: 291
title: "Max Stack"
difficulty: Pro
topics: [Stack & Queues, Design]
tags: [dsa, stack-queues, design]
status: todo
---
# Max Stack

<span class="badge pro">Pro</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Design</span>

> [!abstract] Problem
> Design a stack that also supports finding and removing its maximum element:
> - `push(x)`: push `x` onto the stack.
> - `pop()`: remove and return the top element.
> - `top()`: return the top element without removing it.
> - `peekMax()`: return the largest element in the stack.
> - `popMax()`: remove and return the largest element. If there are several, remove the one **closest to the top**.

## Examples

> [!example] Example 1
> **Input:** `push(5)`, `push(1)`, `push(5)`, `top()`, `popMax()`, `top()`, `peekMax()`, `pop()`, `top()`
> **Output:** `5, 5, 1, 5, 1, 5`
> **Explanation:** `popMax()` removes the top-most 5, leaving `[5, 1]`.

> [!example] Example 2
> **Input:** `push(2)`, `push(7)`, `push(3)`, `popMax()`, `top()`, `peekMax()`
> **Output:** `7, 3, 3`
> **Explanation:** Removing 7 from the middle keeps 2 and 3 in order.

> [!example] Example 3
> **Input:** `push(-1)`, `peekMax()`, `pop()`
> **Output:** `-1, -1`
> **Explanation:** A single element is both the top and the max.

## Constraints

- `-10^7 <= x <= 10^7`
- At most `10^5` calls in total.
- `pop`, `top`, `peekMax` and `popMax` are only called on a non-empty stack.

## Hints

> [!tip]- Hint 1
> A plain stack handles `push`, `pop` and `top`. The hard part is removing the max from the middle quickly.

> [!tip]- Hint 2
> Store elements in a **doubly linked list** (stack order) and keep a **sorted map** from value to the list positions holding it. The map's last key is the max, and its last position is the top-most copy.

## Brute Force

> [!note]- Pseudo Code
> ```
> stack = dynamic array (top at the back)
> push(x): append x
> pop():   remove and return the last element
> top():   return the last element
> peekMax(): scan the array for the largest value
> popMax():
>     find the largest value, scanning from the back so the top-most copy wins
>     erase it from the array and return it
> ```

> [!info] Complexity
> **Time:** `push/pop/top O(1), peekMax/popMax O(n)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class MaxStack {
>     vector<int> st;
> public:
>     void push(int x) { st.push_back(x); }
>     int pop() { int x = st.back(); st.pop_back(); return x; }
>     int top() { return st.back(); }
>     int peekMax() { return *max_element(st.begin(), st.end()); }
>     int popMax() {
>         int best = (int)st.size() - 1;
>         for (int i = (int)st.size() - 1; i >= 0; i--)  // scan from the top
>             if (st[i] > st[best]) best = i;
>         int x = st[best];
>         st.erase(st.begin() + best);  // O(n) shift
>         return x;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> items = doubly linked list (top at the back)
> where = sorted map: value -> list of positions in items (in push order)
> push(x): append x to items, record its position in where[x]
> pop():
>     x = last of items; remove it from items and from the end of where[x]
> top():  return last of items
> peekMax(): return the largest key of where
> popMax():
>     x = largest key; pos = last position in where[x] (top-most copy)
>     remove pos from items and from where[x]; return x
> ```

> [!info] Complexity
> **Time:** `O(log n) per operation` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class MaxStack {
>     list<int> items;                              // back = top of stack
>     map<int, vector<list<int>::iterator>> where;  // value -> positions, oldest first
>     void eraseAt(int x) {
>         auto& v = where[x];
>         items.erase(v.back());
>         v.pop_back();
>         if (v.empty()) where.erase(x);
>     }
> public:
>     void push(int x) { items.push_back(x); where[x].push_back(prev(items.end())); }
>     int pop() { int x = items.back(); eraseAt(x); return x; }  // top is the newest copy of x
>     int top() { return items.back(); }
>     int peekMax() { return where.rbegin()->first; }
>     int popMax() { int x = where.rbegin()->first; eraseAt(x); return x; }  // newest copy = closest to top
> };
> ```

---
[[290-meeting-scheduler|← Prev]] · [[00-index|All Problems]] · [[292-subarrays-with-k-different-integers|Next →]]

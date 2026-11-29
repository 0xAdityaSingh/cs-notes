---
number: 176
title: "Sort a Stack"
difficulty: Core
topics: [Stack & Queues, Recursion & Backtracking]
tags: [dsa, stack-queues, recursion-backtracking]
status: todo
---
# Sort a Stack

<span class="badge core">Core</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Recursion & Backtracking</span>

> [!abstract] Problem
> Given a stack of integers, sort it so that the **largest element is on top**. You may only use stack operations (`push`, `pop`, `top`, `empty`) on the given stack.

## Examples

> [!example] Example 1
> **Input:** `stack (bottom → top) = [41, 3, 32, 2, 11]`
> **Output:** `[2, 3, 11, 32, 41]`
> **Explanation:** 41 ends up on top.

> [!example] Example 2
> **Input:** `stack = [3, 2, 1]`
> **Output:** `[1, 2, 3]`

> [!example] Example 3
> **Input:** `stack = [7]`
> **Output:** `[7]`
> **Explanation:** A single element is already sorted.

## Constraints

- `1 <= stack size <= 10^4`
- `-10^9 <= values <= 10^9`

## Hints

> [!tip]- Hint 1
> The easy route copies everything into an array, sorts it, and pushes it back, but that uses a second container.

> [!tip]- Hint 2
> Recursion can act as the temporary storage: pop the top, sort the rest, then **insert** the popped value into its correct place in the sorted stack (insertion itself is recursive).

## Brute Force

> [!note]- Pseudo Code
> ```
> values = pop everything into an array
> sort values ascending
> push values back in order (largest ends on top)
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(n) extra array`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     void sortStack(stack<int>& st) {
>         vector<int> vals;
>         while (!st.empty()) { vals.push_back(st.top()); st.pop(); }
>         sort(vals.begin(), vals.end());
>         for (int v : vals) st.push(v);  // smallest first, so the largest is on top
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> sortStack(st):
>     if st is empty: return
>     x = st.pop()
>     sortStack(st)
>     insert(st, x)
>
> insert(st, x):
>     if st is empty or st.top <= x: st.push(x); return
>     y = st.pop()
>     insert(st, x)
>     st.push(y)
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n) recursion, no extra container`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     void insert(stack<int>& st, int x) {
>         if (st.empty() || st.top() <= x) { st.push(x); return; }
>         int y = st.top(); st.pop();
>         insert(st, x);  // put x below the bigger values
>         st.push(y);
>     }
> public:
>     void sortStack(stack<int>& st) {
>         if (st.empty()) return;
>         int x = st.top(); st.pop();
>         sortStack(st);
>         insert(st, x);
>     }
> };
> ```

---
[[175-maximum-sum-combination|← Prev]] · [[00-index|All Problems]] · [[177-inorder-successor-and-predecessor-in-bst|Next →]]

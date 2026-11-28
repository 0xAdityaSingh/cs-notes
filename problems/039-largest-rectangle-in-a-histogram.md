---
number: 39
title: "Largest Rectangle in a Histogram"
difficulty: Pro
topics: [Stack & Queues, Monotonic Stack]
tags: [dsa, stack-queues, monotonic-stack]
status: todo
---
# Largest Rectangle in a Histogram

<span class="badge pro">Pro</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Monotonic Stack</span>

> [!abstract] Problem
> Given an array `heights` where each bar has width `1`, return the area of the **largest rectangle** that fits inside the histogram.

## Examples

> [!example] Example 1
> **Input:** `heights = [2, 1, 5, 6, 2, 3]`
> **Output:** `10`
> **Explanation:** Bars `5` and `6` give a `5 × 2` rectangle.

> [!example] Example 2
> **Input:** `heights = [2, 4]`
> **Output:** `4`

> [!example] Example 3
> **Input:** `heights = [3, 3, 3]`
> **Output:** `9`
> **Explanation:** The whole histogram.

## Constraints

- `1 <= heights.length <= 10^5`
- `0 <= heights[i] <= 10^4`

## Hints

> [!tip]- Hint 1
> For each bar used as the **shortest** bar, the rectangle stretches until a shorter bar appears on each side.

> [!tip]- Hint 2
> A **monotonic increasing stack** finds those boundaries. When a shorter bar arrives, pop: the popped bar's rectangle ends here, and starts right after the new stack top.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = 0
> for i from 0 to n-1:
>     minH = infinity
>     for j from i to n-1:
>         minH = min(minH, heights[j])
>         best = max(best, minH * (j - i + 1))
> return best
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int largestRectangleArea(vector<int>& heights) {
>         int n = heights.size(), best = 0;
>         for (int i = 0; i < n; i++) {
>             int minH = INT_MAX;
>             for (int j = i; j < n; j++) {  // every range [i, j]
>                 minH = min(minH, heights[j]);
>                 best = max(best, minH * (j - i + 1));
>             }
>         }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> stack = empty (indices with increasing heights)
> best = 0
> for i from 0 to n:                  // i == n acts as a height-0 bar
>     h = (i == n) ? 0 : heights[i]
>     while stack not empty and heights[stack.top] >= h:
>         height = heights[stack.pop()]
>         left = stack empty ? -1 : stack.top
>         best = max(best, height * (i - left - 1))
>     stack.push(i)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int largestRectangleArea(vector<int>& heights) {
>         int n = heights.size(), best = 0;
>         stack<int> st;  // indices, heights increasing
>         for (int i = 0; i <= n; i++) {
>             int h = i == n ? 0 : heights[i];  // sentinel flushes the stack
>             while (!st.empty() && heights[st.top()] >= h) {
>                 int height = heights[st.top()]; st.pop();
>                 int left = st.empty() ? -1 : st.top();
>                 best = max(best, height * (i - left - 1));
>             }
>             st.push(i);
>         }
>         return best;
>     }
> };
> ```

---
[[038-reverse-ll-in-group-of-given-size-k|← Prev]] · [[00-index|All Problems]] · [[040-insert-interval|Next →]]

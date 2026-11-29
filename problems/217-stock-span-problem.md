---
number: 217
title: "Stock Span Problem"
difficulty: Core
topics: [Stack & Queues, Monotonic Stack]
tags: [dsa, stack-queues, monotonic-stack]
status: todo
---
# Stock Span Problem

<span class="badge core">Core</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Monotonic Stack</span>

> [!abstract] Problem
> Given the daily prices of a stock, return the **span** of each day: the number of consecutive days, ending on that day and going backwards, on which the price was **less than or equal to** that day's price (the day itself counts).

## Examples

> [!example] Example 1
> **Input:** `prices = [100, 80, 60, 70, 60, 75, 85]`
> **Output:** `[1, 1, 1, 2, 1, 4, 6]`
> **Explanation:** On day 5 (price 75), the prices 60, 70, 60 before it are all ≤ 75, so the span is 4.

> [!example] Example 2
> **Input:** `prices = [10, 20, 30]`
> **Output:** `[1, 2, 3]`
> **Explanation:** Rising prices: every earlier day counts.

> [!example] Example 3
> **Input:** `prices = [5]`
> **Output:** `[1]`
> **Explanation:** A single day has span 1.

## Constraints

- `1 <= prices.length <= 10^5`
- `1 <= prices[i] <= 10^5`

## Hints

> [!tip]- Hint 1
> For each day you only need the nearest earlier day with a **strictly higher** price; the span is the distance to it.

> [!tip]- Hint 2
> Keep a stack of indices with decreasing prices. Pop while the top's price is ≤ today's price; the new top is the previous greater day.

## Brute Force

> [!note]- Pseudo Code
> ```
> for i from 0 to n-1:
>     span = 1
>     j = i - 1
>     while j >= 0 and prices[j] <= prices[i]: span += 1, j -= 1
>     result[i] = span
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1) extra`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> stockSpan(vector<int>& prices) {
>         int n = prices.size();
>         vector<int> res(n);
>         for (int i = 0; i < n; i++) {
>             int span = 1;
>             for (int j = i - 1; j >= 0 && prices[j] <= prices[i]; j--) span++;  // walk back
>             res[i] = span;
>         }
>         return res;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> stack = empty (indices, prices strictly decreasing from bottom to top)
> for i from 0 to n-1:
>     while stack not empty and prices[stack.top] <= prices[i]: stack.pop()
>     result[i] = stack empty ? i + 1 : i - stack.top
>     stack.push(i)
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> stockSpan(vector<int>& prices) {
>         int n = prices.size();
>         vector<int> res(n);
>         stack<int> st;  // indices of days with strictly decreasing prices
>         for (int i = 0; i < n; i++) {
>             while (!st.empty() && prices[st.top()] <= prices[i]) st.pop();
>             res[i] = st.empty() ? i + 1 : i - st.top();  // distance to previous greater day
>             st.push(i);
>         }
>         return res;
>     }
> };
> ```

---
[[216-boundary-traversal|← Prev]] · [[00-index|All Problems]] · [[218-count-and-say|Next →]]

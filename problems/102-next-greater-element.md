---
number: 102
title: "Next Greater Element"
difficulty: Core
topics: [Stack & Queues, Monotonic Stack]
tags: [dsa, stack-queues, monotonic-stack]
status: todo
---
# Next Greater Element

<span class="badge core">Core</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Monotonic Stack</span>

> [!abstract] Problem
> Given an array `arr`, return an array `ans` where `ans[i]` is the **first element to the right** of `arr[i]` that is **strictly greater** than it, or `-1` if there isn't one.

## Examples

> [!example] Example 1
> **Input:** `arr = [1, 3, 2, 4]`
> **Output:** `[3, 4, 4, -1]`
> **Explanation:** Nothing to the right of `4` is greater.

> [!example] Example 2
> **Input:** `arr = [6, 8, 0, 1, 3]`
> **Output:** `[8, -1, 1, 3, -1]`

> [!example] Example 3
> **Input:** `arr = [5]`
> **Output:** `[-1]`
> **Explanation:** Single element.

## Constraints

- `1 <= arr.length <= 10^5`
- `0 <= arr[i] <= 10^9`

## Hints

> [!tip]- Hint 1
> For each element, scanning right until something bigger appears is O(n²) on a decreasing array.

> [!tip]- Hint 2
> Scan from the **right** keeping a stack of candidates in decreasing order. Pop everything `<= arr[i]` (it can never be the answer for anything further left); the stack top is then the answer for `i`.

## Brute Force

> [!note]- Pseudo Code
> ```
> for i from 0 to n-1:
>     ans[i] = -1
>     for j from i+1 to n-1:
>         if arr[j] > arr[i]: ans[i] = arr[j]; break
> return ans
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1) extra`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> nextLargerElement(vector<int>& arr) {
>         int n = arr.size();
>         vector<int> ans(n, -1);
>         for (int i = 0; i < n; i++)
>             for (int j = i + 1; j < n; j++)
>                 if (arr[j] > arr[i]) { ans[i] = arr[j]; break; }
>         return ans;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> stack = empty
> for i from n-1 down to 0:
>     while stack not empty and stack.top <= arr[i]: pop
>     ans[i] = stack empty ? -1 : stack.top
>     push arr[i]
> return ans
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> nextLargerElement(vector<int>& arr) {
>         int n = arr.size();
>         vector<int> ans(n);
>         stack<int> st;  // decreasing from bottom to top
>         for (int i = n - 1; i >= 0; i--) {
>             while (!st.empty() && st.top() <= arr[i]) st.pop();  // can't beat arr[i] for anyone to the left
>             ans[i] = st.empty() ? -1 : st.top();
>             st.push(arr[i]);
>         }
>         return ans;
>     }
> };
> ```

---
[[101-reverse-a-number|← Prev]] · [[00-index|All Problems]] · [[103-delete-a-node-in-bst|Next →]]

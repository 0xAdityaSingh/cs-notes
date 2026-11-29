---
number: 194
title: "Next Smaller Element"
difficulty: Core
topics: [Stack & Queues]
tags: [dsa, stack-queues]
status: todo
---
# Next Smaller Element

<span class="badge core">Core</span> <span class="badge topic">Stack & Queues</span>

> [!abstract] Problem
> Given an array `arr`, for every element find the **first element to its right that is strictly smaller**.
> - If there is none, use `-1`.

## Examples

> [!example] Example 1
> **Input:** `arr = [4, 8, 5, 2, 25]`
> **Output:** `[2, 5, 2, -1, -1]`

> [!example] Example 2
> **Input:** `arr = [13, 7, 6, 12]`
> **Output:** `[7, 6, -1, -1]`

> [!example] Example 3
> **Input:** `arr = [1]`
> **Output:** `[-1]`
> **Explanation:** Nothing to the right.

## Constraints

- `1 <= arr.length <= 10^5`
- `-10^9 <= arr[i] <= 10^9`

## Hints

> [!tip]- Hint 1
> For each element, scanning right until something smaller appears is O(n²).

> [!tip]- Hint 2
> Walk from the **right** with a stack kept **increasing**: pop everything `>= arr[i]`; the top that remains is the answer, then push `arr[i]`.

## Brute Force

> [!note]- Pseudo Code
> ```
> for i from 0 to n-1:
>     ans[i] = -1
>     for j from i+1 to n-1:
>         if arr[j] < arr[i]: ans[i] = arr[j]; break
> return ans
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1) extra`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> nextSmallerElement(vector<int>& arr) {
>         int n = arr.size();
>         vector<int> ans(n, -1);
>         for (int i = 0; i < n; i++)
>             for (int j = i + 1; j < n; j++)
>                 if (arr[j] < arr[i]) { ans[i] = arr[j]; break; }  // first smaller to the right
>         return ans;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> stack = empty
> for i from n-1 down to 0:
>     while stack not empty and stack.top >= arr[i]: pop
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
>     vector<int> nextSmallerElement(vector<int>& arr) {
>         int n = arr.size();
>         vector<int> ans(n);
>         stack<int> st;  // candidates to the right, increasing from bottom to top
>         for (int i = n - 1; i >= 0; i--) {
>             while (!st.empty() && st.top() >= arr[i]) st.pop();
>             ans[i] = st.empty() ? -1 : st.top();
>             st.push(arr[i]);
>         }
>         return ans;
>     }
> };
> ```

---
[[193-vertical-order-traversal|← Prev]] · [[00-index|All Problems]] · [[195-print-root-to-leaf-path-in-bt|Next →]]

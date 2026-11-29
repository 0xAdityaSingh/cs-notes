---
number: 331
title: "Sum of Subarray Minimums"
difficulty: Core
topics: [Stack & Queues, Monotonic Stack]
tags: [dsa, stack-queues, monotonic-stack]
status: todo
---
# Sum of Subarray Minimums

<span class="badge core">Core</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Monotonic Stack</span>

> [!abstract] Problem
> Given an integer array `arr`, return the sum of `min(subarray)` over **every** contiguous subarray, modulo `10^9 + 7`.

## Examples

> [!example] Example 1
> **Input:** `arr = [3, 1, 2, 4]`
> **Output:** `17`
> **Explanation:** Minimums: 3, 1, 2, 4, 1, 1, 2, 1, 1, 1, sum 17.

> [!example] Example 2
> **Input:** `arr = [11, 81, 94, 43, 3]`
> **Output:** `444`

> [!example] Example 3
> **Input:** `arr = [2, 2, 2]`
> **Output:** `12`
> **Explanation:** All 6 subarrays have minimum 2; ties must not be double-counted.

## Constraints

- `1 <= arr.length <= 3 * 10^4`
- `1 <= arr[i] <= 3 * 10^4`

## Hints

> [!tip]- Hint 1
> Flip it around: for each `arr[i]`, count how many subarrays have it as their minimum. It contributes `arr[i] · left · right`.

> [!tip]- Hint 2
> `left` = distance to the previous **smaller** element, `right` = distance to the next **smaller-or-equal** element (strict on one side handles ties). Both come from a **monotonic stack**.

## Brute Force

> [!note]- Pseudo Code
> ```
> total = 0
> for i in 0..n-1:
>     m = infinity
>     for j in i..n-1:
>         m = min(m, arr[j])
>         total += m
> return total mod MOD
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int sumSubarrayMins(vector<int>& arr) {
>         const long long MOD = 1e9 + 7;
>         long long total = 0;
>         for (size_t i = 0; i < arr.size(); i++) {
>             int m = INT_MAX;
>             for (size_t j = i; j < arr.size(); j++) {  // extend the subarray, keep its min
>                 m = min(m, arr[j]);
>                 total += m;
>             }
>         }
>         return total % MOD;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> left[i]  = i - (index of previous element < arr[i])          // or i + 1 if none
> right[i] = (index of next element <= arr[i]) - i             // or n - i if none
> both via a monotonic increasing stack
> return sum(arr[i] * left[i] * right[i]) mod MOD
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int sumSubarrayMins(vector<int>& arr) {
>         const long long MOD = 1e9 + 7;
>         int n = arr.size();
>         vector<int> left(n), right(n);
>         stack<int> st;
>         for (int i = 0; i < n; i++) {  // previous strictly smaller
>             while (!st.empty() && arr[st.top()] >= arr[i]) st.pop();
>             left[i] = st.empty() ? i + 1 : i - st.top();
>             st.push(i);
>         }
>         while (!st.empty()) st.pop();
>         for (int i = n - 1; i >= 0; i--) {  // next smaller or equal
>             while (!st.empty() && arr[st.top()] > arr[i]) st.pop();
>             right[i] = st.empty() ? n - i : st.top() - i;
>             st.push(i);
>         }
>         long long total = 0;
>         for (int i = 0; i < n; i++) total = (total + (long long)arr[i] * left[i] % MOD * right[i]) % MOD;
>         return total;
>     }
> };
> ```

---
[[330-partition-a-set-into-two-subsets-with-minimum-absolute-sum-difference|← Prev]] · [[00-index|All Problems]] · [[332-binary-tree-vertical-order-traversal|Next →]]

---
number: 188
title: "Maximum Sum Increasing Subsequence"
difficulty: Core
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Maximum Sum Increasing Subsequence

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> Given an array `arr` of positive integers, return the **maximum sum** of a **strictly increasing subsequence**.
> - A subsequence keeps the original order but may skip elements.

## Examples

> [!example] Example 1
> **Input:** `arr = [1, 101, 2, 3, 100]`
> **Output:** `106`
> **Explanation:** `1 + 2 + 3 + 100`.

> [!example] Example 2
> **Input:** `arr = [3, 4, 5, 10]`
> **Output:** `22`
> **Explanation:** The whole array is increasing.

> [!example] Example 3
> **Input:** `arr = [10, 5, 4, 3]`
> **Output:** `10`
> **Explanation:** Strictly decreasing: the best is a single element.

## Constraints

- `1 <= arr.length <= 10^3`
- `1 <= arr[i] <= 10^5`

## Hints

> [!tip]- Hint 1
> This is Longest Increasing Subsequence with **sums** instead of lengths.

> [!tip]- Hint 2
> `dp[i]` = best sum of an increasing subsequence ending at `i` = `arr[i] + max(dp[j])` over `j < i` with `arr[j] < arr[i]`.

## Brute Force

> [!note]- Pseudo Code
> ```
> best(i, prev):          // choose from arr[i..], last taken index = prev
>     if i == n: return 0
>     skip = best(i + 1, prev)
>     if prev == -1 or arr[i] > arr[prev]:
>         return max(skip, arr[i] + best(i + 1, i))
>     return skip
> return best(0, -1)
> ```

> [!info] Complexity
> **Time:** `O(2^n)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int best(vector<int>& a, int i, int prev) {
>         if (i == (int)a.size()) return 0;
>         int skip = best(a, i + 1, prev);
>         if (prev == -1 || a[i] > a[prev]) return max(skip, a[i] + best(a, i + 1, i));  // take a[i]
>         return skip;
>     }
> public:
>     int maxSumIS(vector<int>& arr) { return best(arr, 0, -1); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dp[i] = arr[i] for every i
> for i from 1 to n-1:
>     for j from 0 to i-1:
>         if arr[j] < arr[i]: dp[i] = max(dp[i], dp[j] + arr[i])
> return max(dp)
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maxSumIS(vector<int>& arr) {
>         int n = arr.size();
>         vector<int> dp(arr);  // dp[i] = best sum ending at i
>         for (int i = 1; i < n; i++)
>             for (int j = 0; j < i; j++)
>                 if (arr[j] < arr[i]) dp[i] = max(dp[i], dp[j] + arr[i]);
>         return *max_element(dp.begin(), dp.end());
>     }
> };
> ```

---
[[187-minimum-coins|← Prev]] · [[00-index|All Problems]] · [[189-reverse-every-word-in-a-string|Next →]]

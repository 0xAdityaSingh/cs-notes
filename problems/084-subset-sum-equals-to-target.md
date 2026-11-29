---
number: 84
title: "Subset Sum Equals to Target"
difficulty: Core
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Subset Sum Equals to Target

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> Given an array `arr` of positive integers and an integer `target`, return `true` if some **subset** of `arr` sums exactly to `target`, otherwise `false`.

## Examples

> [!example] Example 1
> **Input:** `arr = [1, 2, 3, 4, 5]`, `target = 9`
> **Output:** `true`
> **Explanation:** `4 + 5 = 9` (also `2 + 3 + 4`).

> [!example] Example 2
> **Input:** `arr = [4, 3, 2, 1]`, `target = 15`
> **Output:** `false`
> **Explanation:** The whole array only sums to 10.

> [!example] Example 3
> **Input:** `arr = [5]`, `target = 5`
> **Output:** `true`
> **Explanation:** The single element is the subset.

## Constraints

- `1 <= arr.length <= 100`
- `1 <= arr[i] <= 1000`
- `1 <= target <= 1000`

## Hints

> [!tip]- Hint 1
> Every element is either in the subset or not. Recursively try both choices for each index.

> [!tip]- Hint 2
> The recursion only depends on `(index, remaining target)`, so it has `n × target` distinct states. Fill a boolean table `dp[t]` = "some prefix subset sums to `t`", iterating `t` **downwards** so each element is used once.

## Brute Force

> [!note]- Pseudo Code
> ```
> can(i, t):
>     if t == 0: return true
>     if i == n or t < 0: return false
>     return can(i + 1, t - arr[i]) or can(i + 1, t)
> return can(0, target)
> ```

> [!info] Complexity
> **Time:** `O(2^n)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     bool can(const vector<int>& a, int i, int t) {
>         if (t == 0) return true;
>         if (i == (int)a.size() || t < 0) return false;
>         return can(a, i + 1, t - a[i]) || can(a, i + 1, t);  // take or skip a[i]
>     }
> public:
>     bool isSubsetSum(vector<int>& arr, int target) { return can(arr, 0, target); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dp = array of target+1 false, dp[0] = true
> for x in arr:
>     for t from target down to x:
>         dp[t] = dp[t] or dp[t - x]
> return dp[target]
> ```

> [!info] Complexity
> **Time:** `O(n · target)` · **Space:** `O(target)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isSubsetSum(vector<int>& arr, int target) {
>         vector<bool> dp(target + 1, false);
>         dp[0] = true;  // empty subset
>         for (int x : arr)
>             for (int t = target; t >= x; t--)  // downwards: use x at most once
>                 if (dp[t - x]) dp[t] = true;
>         return dp[target];
>     }
> };
> ```

---
[[083-majority-element-i|← Prev]] · [[00-index|All Problems]] · [[085-asteroid-collision|Next →]]

---
number: 86
title: "Partition Equal Subset Sum"
difficulty: Core
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Partition Equal Subset Sum

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> Given an array `nums` of positive integers, return `true` if it can be split into **two subsets with equal sums**.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 5, 11, 5]`
> **Output:** `true`
> **Explanation:** `[1, 5, 5]` and `[11]` both sum to 11.

> [!example] Example 2
> **Input:** `nums = [1, 2, 3, 5]`
> **Output:** `false`
> **Explanation:** The total 11 is odd, so no equal split exists.

> [!example] Example 3
> **Input:** `nums = [2]`
> **Output:** `false`
> **Explanation:** One element can't be split into two equal halves.

## Constraints

- `1 <= nums.length <= 200`
- `1 <= nums[i] <= 100`

## Hints

> [!tip]- Hint 1
> If the total is odd, the answer is `false`. Otherwise you need a subset summing to `total / 2`.

> [!tip]- Hint 2
> That's exactly **Subset Sum** with `target = total / 2`: a 1D boolean DP over sums, filled from high to low.

## Brute Force

> [!note]- Pseudo Code
> ```
> total = sum(nums); if total is odd: return false
> can(i, t):
>     if t == 0: return true
>     if i == n or t < 0: return false
>     return can(i + 1, t - nums[i]) or can(i + 1, t)
> return can(0, total / 2)
> ```

> [!info] Complexity
> **Time:** `O(2^n)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     bool can(const vector<int>& a, int i, int t) {
>         if (t == 0) return true;
>         if (i == (int)a.size() || t < 0) return false;
>         return can(a, i + 1, t - a[i]) || can(a, i + 1, t);
>     }
> public:
>     bool canPartition(vector<int>& nums) {
>         int total = accumulate(nums.begin(), nums.end(), 0);
>         if (total % 2) return false;  // odd total can't split evenly
>         return can(nums, 0, total / 2);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> total = sum(nums); if total is odd: return false
> half = total / 2
> dp = array of half+1 false, dp[0] = true
> for x in nums:
>     for t from half down to x: dp[t] = dp[t] or dp[t - x]
> return dp[half]
> ```

> [!info] Complexity
> **Time:** `O(n · sum)` · **Space:** `O(sum)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool canPartition(vector<int>& nums) {
>         int total = accumulate(nums.begin(), nums.end(), 0);
>         if (total % 2) return false;
>         int half = total / 2;
>         vector<bool> dp(half + 1, false);
>         dp[0] = true;
>         for (int x : nums)
>             for (int t = half; t >= x; t--)  // high to low: each number used once
>                 if (dp[t - x]) dp[t] = true;
>         return dp[half];
>     }
> };
> ```

---
[[085-asteroid-collision|← Prev]] · [[00-index|All Problems]] · [[087-roman-to-integer|Next →]]

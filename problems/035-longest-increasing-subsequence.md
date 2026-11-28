---
number: 35
title: "Longest Increasing Subsequence"
difficulty: Core
topics: [Dynamic Programming, Binary Search]
tags: [dsa, dynamic-programming, binary-search]
status: todo
---
# Longest Increasing Subsequence

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span> <span class="badge topic">Binary Search</span>

> [!abstract] Problem
> Given an integer array `nums`, return the length of the **longest strictly increasing subsequence**.

## Examples

> [!example] Example 1
> **Input:** `nums = [10, 9, 2, 5, 3, 7, 101, 18]`
> **Output:** `4`
> **Explanation:** `[2, 3, 7, 101]`.

> [!example] Example 2
> **Input:** `nums = [0, 1, 0, 3, 2, 3]`
> **Output:** `4`
> **Explanation:** `[0, 1, 2, 3]`.

> [!example] Example 3
> **Input:** `nums = [7, 7, 7, 7]`
> **Output:** `1`
> **Explanation:** Strictly increasing, so equal values don't chain.

## Constraints

- `1 <= nums.length <= 2500`
- `-10^4 <= nums[i] <= 10^4`

## Hints

> [!tip]- Hint 1
> Let `dp[i]` be the LIS ending at index `i`. It's `1 + max(dp[j])` over every `j < i` with `nums[j] < nums[i]`.

> [!tip]- Hint 2
> Faster: keep `tails`, where `tails[len]` is the smallest possible tail of an increasing subsequence of length `len + 1`. For each number, **binary search** its spot in `tails` and replace it.

## Brute Force

> [!note]- Pseudo Code
> ```
> dp = array of n ones
> for i from 1 to n-1:
>     for j from 0 to i-1:
>         if nums[j] < nums[i]: dp[i] = max(dp[i], dp[j] + 1)
> return max(dp)
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int lengthOfLIS(vector<int>& nums) {
>         int n = nums.size();
>         vector<int> dp(n, 1);  // LIS ending exactly at i
>         for (int i = 1; i < n; i++)
>             for (int j = 0; j < i; j++)
>                 if (nums[j] < nums[i]) dp[i] = max(dp[i], dp[j] + 1);
>         return *max_element(dp.begin(), dp.end());
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> tails = empty list
> for x in nums:
>     pos = first index in tails with tails[pos] >= x   (binary search)
>     if pos == tails.size: tails.append(x)
>     else: tails[pos] = x
> return tails.size
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int lengthOfLIS(vector<int>& nums) {
>         vector<int> tails;  // tails[i] = smallest tail of an increasing run of length i+1
>         for (int x : nums) {
>             auto it = lower_bound(tails.begin(), tails.end(), x);
>             if (it == tails.end()) tails.push_back(x);
>             else *it = x;
>         }
>         return tails.size();
>     }
> };
> ```

---
[[034-set-matrix-zeroes|← Prev]] · [[00-index|All Problems]] · [[036-sort-an-array-of-0s-1s-and-2s|Next →]]

---
number: 12
title: "Kadane's Algorithm"
difficulty: Core
topics: [Arrays, Dynamic Programming]
tags: [dsa, arrays, dynamic-programming]
status: todo
---
# Kadane's Algorithm

<span class="badge core">Core</span> <span class="badge topic">Arrays</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> Given an integer array `nums`, find the contiguous **subarray with the largest sum** and return that sum. The subarray must contain at least one element.

## Examples

> [!example] Example 1
> **Input:** `nums = [2, 3, 5, -2, 7, -4]`
> **Output:** `15`
> **Explanation:** Subarray `[2, 3, 5, -2, 7]`.

> [!example] Example 2
> **Input:** `nums = [-2, -3, -7, -2, -10, -4]`
> **Output:** `-2`
> **Explanation:** All negative: pick the largest single element.

> [!example] Example 3
> **Input:** `nums = [5, 4, -1, 7, 8]`
> **Output:** `23`
> **Explanation:** The whole array.

## Constraints

- `1 <= nums.length <= 10^5`
- `-10^4 <= nums[i] <= 10^4`

## Hints

> [!tip]- Hint 1
> Checking every subarray is O(n²). When does it make sense to throw away the running sum you've built so far?

> [!tip]- Hint 2
> Keep a running `sum`. If it ever drops below zero, it can only hurt future subarrays, so reset it to `0`. Track the best `sum` seen.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = -infinity
> for i from 0 to n-1:
>     sum = 0
>     for j from i to n-1:
>         sum += nums[j]
>         best = max(best, sum)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maxSubArray(vector<int>& nums) {
>         int n = nums.size(), best = INT_MIN;
>         for (int i = 0; i < n; i++) {
>             int sum = 0;
>             for (int j = i; j < n; j++) {  // every subarray starting at i
>                 sum += nums[j];
>                 best = max(best, sum);
>             }
>         }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> best = -infinity, sum = 0
> for x in nums:
>     sum += x
>     best = max(best, sum)
>     if sum < 0: sum = 0
> return best
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maxSubArray(vector<int>& nums) {
>         int best = INT_MIN, sum = 0;
>         for (int x : nums) {
>             sum += x;
>             best = max(best, sum);
>             if (sum < 0) sum = 0;  // a negative prefix never helps
>         }
>         return best;
>     }
> };
> ```

---
[[011-trie-implementation-and-operations|← Prev]] · [[00-index|All Problems]] · [[013-search-in-bst|Next →]]

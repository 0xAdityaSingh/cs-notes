---
number: 330
title: "Partition a Set into Two Subsets with Minimum Absolute Sum Difference"
difficulty: Pro
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Partition a Set into Two Subsets with Minimum Absolute Sum Difference

<span class="badge pro">Pro</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> Given an array `nums` of non-negative integers, split it into two subsets (every element goes into exactly one; a subset may be empty) so that the **absolute difference** of their sums is as small as possible. Return that minimum difference.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 6, 11, 5]`
> **Output:** `1`
> **Explanation:** `{1, 5, 6}` sums to 12 and `{11}` to 11.

> [!example] Example 2
> **Input:** `nums = [8, 6, 5]`
> **Output:** `3`
> **Explanation:** `{8}` vs `{6, 5}`: 8 vs 11.

> [!example] Example 3
> **Input:** `nums = [3]`
> **Output:** `3`
> **Explanation:** One subset is `{3}`, the other is empty.

## Constraints

- `1 <= nums.length <= 200`
- `0 <= nums[i]`, total sum `<= 10^4`

## Hints

> [!tip]- Hint 1
> If one subset sums to `s`, the other sums to `total - s`, so the difference is `|total - 2s|`. You only need to know which sums `s` are achievable.

> [!tip]- Hint 2
> Run a **subset-sum DP**: `can[s]` = some subset sums to `s`. Then pick the achievable `s <= total/2` closest to `total/2`.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = infinity
> for every subset mask of nums:
>     s = sum of chosen elements
>     best = min(best, |total - 2s|)
> return best
> ```

> [!info] Complexity
> **Time:** `O(2^n · n)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int minDifference(vector<int>& nums) {
>         int n = nums.size(), total = accumulate(nums.begin(), nums.end(), 0), best = INT_MAX;
>         for (long long mask = 0; mask < (1LL << n); mask++) {  // every split
>             int s = 0;
>             for (int i = 0; i < n; i++) if (mask >> i & 1) s += nums[i];
>             best = min(best, abs(total - 2 * s));
>         }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> can = boolean array of size total + 1, can[0] = true
> for x in nums:
>     for s from total down to x:
>         can[s] = can[s] or can[s - x]
> for s from total / 2 down to 0:
>     if can[s]: return total - 2s
> ```

> [!info] Complexity
> **Time:** `O(n · total)` · **Space:** `O(total)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int minDifference(vector<int>& nums) {
>         int total = accumulate(nums.begin(), nums.end(), 0);
>         vector<char> can(total + 1, 0);
>         can[0] = 1;
>         for (int x : nums)
>             for (int s = total; s >= x; s--)  // backwards so x is used at most once
>                 if (can[s - x]) can[s] = 1;
>         for (int s = total / 2; s >= 0; s--)
>             if (can[s]) return total - 2 * s;
>         return total;
>     }
> };
> ```

---
[[329-fruit-into-baskets|← Prev]] · [[00-index|All Problems]] · [[331-sum-of-subarray-minimums|Next →]]

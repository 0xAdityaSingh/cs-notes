---
number: 166
title: "Power Set"
difficulty: Core
topics: [Recursion & Backtracking, Bit Manipulation]
tags: [dsa, recursion-backtracking, bit-manipulation]
status: todo
---
# Power Set

<span class="badge core">Core</span> <span class="badge topic">Recursion & Backtracking</span> <span class="badge topic">Bit Manipulation</span>

> [!abstract] Problem
> Given an array `nums` of **distinct** integers, return **all subsets** (the power set), including the empty set.
> - The result must not contain duplicate subsets; return it in any order.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 2, 3]`
> **Output:** `[[], [1], [2], [1,2], [3], [1,3], [2,3], [1,2,3]]`
> **Explanation:** 2³ = 8 subsets.

> [!example] Example 2
> **Input:** `nums = [0]`
> **Output:** `[[], [0]]`

> [!example] Example 3
> **Input:** `nums = [5, 9]`
> **Output:** `[[], [5], [9], [5,9]]`

## Constraints

- `1 <= nums.length <= 10`
- `-10 <= nums[i] <= 10`
- All values are distinct.

## Hints

> [!tip]- Hint 1
> Each element is either in a subset or not, so there are `2^n` subsets. The bits of the numbers `0 .. 2^n - 1` describe them all.

> [!tip]- Hint 2
> With backtracking, at index `i` either **take** `nums[i]` or **skip** it, recording the current path when `i == n`. Output size is `2^n · n`, so no method beats that.

## Brute Force

> [!note]- Pseudo Code
> ```
> result = []
> for mask from 0 to 2^n - 1:
>     subset = [nums[i] for every bit i set in mask]
>     result.append(subset)
> return result
> ```

> [!info] Complexity
> **Time:** `O(2^n · n)` · **Space:** `O(2^n · n) output`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<int>> powerSet(vector<int>& nums) {
>         int n = nums.size();
>         vector<vector<int>> result;
>         for (int mask = 0; mask < (1 << n); mask++) {
>             vector<int> subset;
>             for (int i = 0; i < n; i++)
>                 if (mask >> i & 1) subset.push_back(nums[i]);  // bit i = include nums[i]
>             result.push_back(subset);
>         }
>         return result;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> solve(i, path):
>     if i == n: result.append(path); return
>     path.push(nums[i]); solve(i + 1, path); path.pop()   // take
>     solve(i + 1, path)                                    // skip
> solve(0, [])
> ```

> [!info] Complexity
> **Time:** `O(2^n · n), optimal (that's the output size)` · **Space:** `O(n) recursion + output`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     void solve(int i, vector<int>& nums, vector<int>& path, vector<vector<int>>& result) {
>         if (i == (int)nums.size()) { result.push_back(path); return; }
>         path.push_back(nums[i]);
>         solve(i + 1, nums, path, result);  // take nums[i]
>         path.pop_back();
>         solve(i + 1, nums, path, result);  // skip nums[i]
>     }
> public:
>     vector<vector<int>> powerSet(vector<int>& nums) {
>         vector<vector<int>> result;
>         vector<int> path;
>         solve(0, nums, path, result);
>         return result;
>     }
> };
> ```

---
[[165-minimize-max-distance-to-gas-station|← Prev]] · [[00-index|All Problems]] · [[167-find-the-intersection-point-of-y-ll|Next →]]

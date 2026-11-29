---
number: 266
title: "Power Set (Bit Manipulation)"
difficulty: Core
topics: [Bit Manipulation, Recursion & Backtracking]
tags: [dsa, bit-manipulation, recursion-backtracking]
status: todo
---
# Power Set (Bit Manipulation)

<span class="badge core">Core</span> <span class="badge topic">Bit Manipulation</span> <span class="badge topic">Recursion & Backtracking</span>

> [!abstract] Problem
> Given an array `nums` of **distinct** integers, return **all possible subsets** (the power set). The answer must not contain duplicate subsets; any order is fine.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 2, 3]`
> **Output:** `[[], [1], [2], [1,2], [3], [1,3], [2,3], [1,2,3]]`
> **Explanation:** `2^3 = 8` subsets.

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
> Each element is either in a subset or not, so there are `2^n` subsets. Each subset matches an `n`-bit number.

> [!tip]- Hint 2
> Loop `mask` from `0` to `2^n - 1`; bit `i` of `mask` says whether `nums[i]` is in that subset.

## Brute Force

> [!note]- Pseudo Code
> ```
> result = []
> solve(i, path):
>     if i == n: result.append(copy of path); return
>     solve(i + 1, path)                 // skip nums[i]
>     path.push(nums[i])
>     solve(i + 1, path)                 // take nums[i]
>     path.pop()
> solve(0, [])
> return result
> ```

> [!info] Complexity
> **Time:** `O(2^n · n)` · **Space:** `O(n) recursion + output`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     void solve(int i, vector<int>& nums, vector<int>& path, vector<vector<int>>& out) {
>         if (i == (int)nums.size()) { out.push_back(path); return; }
>         solve(i + 1, nums, path, out);          // leave nums[i] out
>         path.push_back(nums[i]);
>         solve(i + 1, nums, path, out);          // put nums[i] in
>         path.pop_back();
>     }
> public:
>     vector<vector<int>> subsets(vector<int>& nums) {
>         vector<vector<int>> out;
>         vector<int> path;
>         solve(0, nums, path, out);
>         return out;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> result = []
> for mask from 0 to 2^n - 1:
>     subset = []
>     for i from 0 to n-1:
>         if bit i of mask is set: subset.append(nums[i])
>     result.append(subset)
> return result
> ```

> [!info] Complexity
> **Time:** `O(2^n · n)` · **Space:** `O(1) extra besides the output`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<int>> subsets(vector<int>& nums) {
>         int n = nums.size();
>         vector<vector<int>> out;
>         for (int mask = 0; mask < (1 << n); mask++) {
>             vector<int> subset;
>             for (int i = 0; i < n; i++)
>                 if (mask >> i & 1) subset.push_back(nums[i]);  // bit i = take nums[i]
>             out.push_back(subset);
>         }
>         return out;
>     }
> };
> ```

---
[[265-count-subarrays-with-given-sum|← Prev]] · [[00-index|All Problems]] · [[267-number-of-digit-one|Next →]]

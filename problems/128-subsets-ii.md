---
number: 128
title: "Subsets II"
difficulty: Core
topics: [Recursion & Backtracking]
tags: [dsa, recursion-backtracking]
status: todo
---
# Subsets II

<span class="badge core">Core</span> <span class="badge topic">Recursion & Backtracking</span>

> [!abstract] Problem
> Given an integer array `nums` that **may contain duplicates**, return all possible subsets (the power set).
> - The result must not contain duplicate subsets.
> - Return the subsets in any order.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 2, 2]`
> **Output:** `[[], [1], [1,2], [1,2,2], [2], [2,2]]`
> **Explanation:** `[1,2]` appears only once even though there are two 2s.

> [!example] Example 2
> **Input:** `nums = [0]`
> **Output:** `[[], [0]]`

> [!example] Example 3
> **Input:** `nums = [4, 4, 4]`
> **Output:** `[[], [4], [4,4], [4,4,4]]`
> **Explanation:** All equal values: only the count matters.

## Constraints

- `1 <= nums.length <= 10`
- `-10 <= nums[i] <= 10`

## Hints

> [!tip]- Hint 1
> Generating all `2^n` subsets and removing duplicates with a set works if every subset is sorted first.

> [!tip]- Hint 2
> **Sort** the array. While backtracking, at each depth skip `nums[i]` if `i > start` and `nums[i] == nums[i-1]`, since that choice was already explored by the first copy.

## Brute Force

> [!note]- Pseudo Code
> ```
> sort nums
> seen = empty set
> for mask in 0 .. 2^n - 1:
>     subset = [nums[i] for every set bit i]   // already in sorted order
>     seen.add(subset)
> return list(seen)
> ```

> [!info] Complexity
> **Time:** `O(2^n · n log(2^n))` · **Space:** `O(2^n · n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<int>> subsetsWithDup(vector<int>& nums) {
>         sort(nums.begin(), nums.end());
>         int n = nums.size();
>         set<vector<int>> seen;  // removes duplicate subsets
>         for (int mask = 0; mask < (1 << n); mask++) {
>             vector<int> sub;
>             for (int i = 0; i < n; i++)
>                 if (mask & (1 << i)) sub.push_back(nums[i]);
>             seen.insert(sub);
>         }
>         return vector<vector<int>>(seen.begin(), seen.end());
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> sort nums
> build(start, path):
>     result.append(path)
>     for i from start to n-1:
>         if i > start and nums[i] == nums[i-1]: continue   // same value at same depth
>         path.push(nums[i]); build(i + 1, path); path.pop()
> build(0, [])
> ```

> [!info] Complexity
> **Time:** `O(2^n · n)` · **Space:** `O(n) recursion + output`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     void build(int start, vector<int>& nums, vector<int>& path, vector<vector<int>>& res) {
>         res.push_back(path);
>         for (int i = start; i < (int)nums.size(); i++) {
>             if (i > start && nums[i] == nums[i - 1]) continue;  // skip duplicate choice at this depth
>             path.push_back(nums[i]);
>             build(i + 1, nums, path, res);
>             path.pop_back();
>         }
>     }
> public:
>     vector<vector<int>> subsetsWithDup(vector<int>& nums) {
>         sort(nums.begin(), nums.end());
>         vector<vector<int>> res;
>         vector<int> path;
>         build(0, nums, path, res);
>         return res;
>     }
> };
> ```

---
[[127-floyd-warshall-algorithm|← Prev]] · [[00-index|All Problems]] · [[129-find-peak-element|Next →]]

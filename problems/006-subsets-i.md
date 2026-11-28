---
number: 6
title: "Subsets I"
difficulty: Core
topics: [Recursion & Backtracking, Bit Manipulation]
tags: [dsa, recursion-backtracking, bit-manipulation]
status: todo
---
# Subsets I

<span class="badge core">Core</span> <span class="badge topic">Recursion & Backtracking</span> <span class="badge topic">Bit Manipulation</span>

> [!abstract] Problem
> Given an array `nums` of `n` integers, return the **sum of every subset** (all `2^n` of them, including the empty subset) in any order.

## Examples

> [!example] Example 1
> **Input:** `nums = [2, 3]`
> **Output:** `[0, 2, 3, 5]`
> **Explanation:** Subsets are `[]`, `[2]`, `[3]`, `[2, 3]`.

> [!example] Example 2
> **Input:** `nums = [5, 2, 1]`
> **Output:** `[0, 1, 2, 3, 5, 6, 7, 8]`
> **Explanation:** Eight subsets, one sum each.

> [!example] Example 3
> **Input:** `nums = [1]`
> **Output:** `[0, 1]`
> **Explanation:** Empty subset and the single element.

## Constraints

- `1 <= n <= 15`
- `0 <= nums[i] <= 10^4`

## Hints

> [!tip]- Hint 1
> Every element has exactly two choices: in the subset or not. That gives `2^n` subsets.

> [!tip]- Hint 2
> Write a recursion `f(index, sum)`: either **pick** `nums[index]` (add it to `sum`) or **skip** it, and record `sum` when `index == n`.

## Brute Force

> [!note]- Pseudo Code
> ```
> result = []
> for mask from 0 to 2^n - 1:
>     sum = 0
>     for i from 0 to n-1:
>         if bit i of mask is set: sum += nums[i]
>     result.append(sum)
> return result
> ```

> [!info] Complexity
> **Time:** `O(2^n · n)` · **Space:** `O(2^n) for the output`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> subsetSums(vector<int>& nums) {
>         int n = nums.size();
>         vector<int> result;
>         for (int mask = 0; mask < (1 << n); mask++) {
>             int sum = 0;
>             for (int i = 0; i < n; i++)
>                 if (mask & (1 << i)) sum += nums[i];  // bit i set -> nums[i] is in the subset
>             result.push_back(sum);
>         }
>         return result;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> solve(index, sum):
>     if index == n:
>         result.append(sum)
>         return
>     solve(index + 1, sum + nums[index])   // pick
>     solve(index + 1, sum)                 // skip
>
> solve(0, 0)
> return result
> ```

> [!info] Complexity
> **Time:** `O(2^n)` · **Space:** `O(n) recursion + O(2^n) output`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     void solve(int i, int sum, vector<int>& nums, vector<int>& result) {
>         if (i == (int)nums.size()) { result.push_back(sum); return; }
>         solve(i + 1, sum + nums[i], nums, result);  // pick
>         solve(i + 1, sum, nums, result);            // skip
>     }
> public:
>     vector<int> subsetSums(vector<int>& nums) {
>         vector<int> result;
>         solve(0, 0, nums, result);
>         return result;
>     }
> };
> ```

---
[[005-number-of-islands|← Prev]] · [[00-index|All Problems]] · [[007-climbing-stairs|Next →]]

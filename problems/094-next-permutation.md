---
number: 94
title: "Next Permutation"
difficulty: Core
topics: [Arrays]
tags: [dsa, arrays]
status: todo
---
# Next Permutation

<span class="badge core">Core</span> <span class="badge topic">Arrays</span>

> [!abstract] Problem
> Rearrange `nums` **in place** into the **next lexicographically greater permutation**. If it's already the largest permutation, rearrange it into the smallest one (sorted ascending).

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 2, 3]`
> **Output:** `[1, 3, 2]`

> [!example] Example 2
> **Input:** `nums = [3, 2, 1]`
> **Output:** `[1, 2, 3]`
> **Explanation:** Already the largest, so wrap around to the smallest.

> [!example] Example 3
> **Input:** `nums = [1, 1, 5]`
> **Output:** `[1, 5, 1]`
> **Explanation:** Duplicates are allowed.

## Constraints

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 100`

## Hints

> [!tip]- Hint 1
> You could list every distinct permutation in sorted order and pick the one right after the current array, but that's factorial time.

> [!tip]- Hint 2
> From the right, find the first index `i` with `nums[i] < nums[i+1]`. Swap `nums[i]` with the smallest element to its right that's larger than it, then **reverse** the suffix after `i`. If there's no such `i`, reverse the whole array.

## Brute Force

> [!note]- Pseudo Code
> ```
> perms = all distinct permutations of nums, sorted
> find the first permutation greater than nums
> if none: answer = perms[0] (smallest)
> copy answer into nums
> ```

> [!info] Complexity
> **Time:** `O(n! · n)` · **Space:** `O(n! · n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     void gen(vector<int>& cur, vector<bool>& used, const vector<int>& a, set<vector<int>>& out) {
>         if (cur.size() == a.size()) { out.insert(cur); return; }
>         for (size_t i = 0; i < a.size(); i++)
>             if (!used[i]) {
>                 used[i] = true; cur.push_back(a[i]);
>                 gen(cur, used, a, out);
>                 cur.pop_back(); used[i] = false;
>             }
>     }
> public:
>     void nextPermutation(vector<int>& nums) {
>         set<vector<int>> perms;  // sorted, distinct
>         vector<int> cur; vector<bool> used(nums.size(), false);
>         gen(cur, used, nums, perms);
>         auto it = perms.upper_bound(nums);
>         nums = (it == perms.end()) ? *perms.begin() : *it;  // wrap to the smallest
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> i = n - 2
> while i >= 0 and nums[i] >= nums[i+1]: i -= 1
> if i >= 0:
>     j = n - 1
>     while nums[j] <= nums[i]: j -= 1
>     swap(nums[i], nums[j])
> reverse(nums[i+1 .. n-1])
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     void nextPermutation(vector<int>& nums) {
>         int n = nums.size(), i = n - 2;
>         while (i >= 0 && nums[i] >= nums[i + 1]) i--;      // first dip from the right
>         if (i >= 0) {
>             int j = n - 1;
>             while (nums[j] <= nums[i]) j--;                // smallest larger element on the right
>             swap(nums[i], nums[j]);
>         }
>         reverse(nums.begin() + i + 1, nums.end());          // suffix becomes ascending
>     }
> };
> ```

---
[[093-add-two-numbers-in-linked-list|← Prev]] · [[00-index|All Problems]] · [[095-coin-change-ii|Next →]]

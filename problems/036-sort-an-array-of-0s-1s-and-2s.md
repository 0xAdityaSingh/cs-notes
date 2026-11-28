---
number: 36
title: "Sort an Array of 0's, 1's and 2's"
difficulty: Core
topics: [Arrays, Two Pointers]
tags: [dsa, arrays, two-pointers]
status: todo
---
# Sort an Array of 0's, 1's and 2's

<span class="badge core">Core</span> <span class="badge topic">Arrays</span> <span class="badge topic">Two Pointers</span>

> [!abstract] Problem
> Given an array `nums` containing only `0`, `1` and `2`, sort it **in place** so that all `0`s come first, then `1`s, then `2`s. Don't use a library sort.

## Examples

> [!example] Example 1
> **Input:** `nums = [2, 0, 2, 1, 1, 0]`
> **Output:** `[0, 0, 1, 1, 2, 2]`

> [!example] Example 2
> **Input:** `nums = [2, 0, 1]`
> **Output:** `[0, 1, 2]`

> [!example] Example 3
> **Input:** `nums = [1]`
> **Output:** `[1]`

## Constraints

- `1 <= nums.length <= 300`
- `nums[i]` is `0`, `1` or `2`

## Hints

> [!tip]- Hint 1
> Only three values are possible, so you could count each one and overwrite the array.

> [!tip]- Hint 2
> Do it in **one pass** with three pointers (Dutch National Flag): `low` for the next 0, `mid` scanning, `high` for the next 2.

## Brute Force

> [!note]- Pseudo Code
> ```
> count0, count1, count2 = counts of each value
> overwrite nums with count0 zeros, then count1 ones, then count2 twos
> ```

> [!info] Complexity
> **Time:** `O(n), two passes` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     void sortColors(vector<int>& nums) {
>         int count[3] = {0, 0, 0};
>         for (int x : nums) count[x]++;
>         int i = 0;
>         for (int v = 0; v < 3; v++)
>             while (count[v]--) nums[i++] = v;  // rewrite in order
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> low = 0, mid = 0, high = n - 1
> while mid <= high:
>     if nums[mid] == 0: swap(nums[low], nums[mid]); low += 1; mid += 1
>     else if nums[mid] == 1: mid += 1
>     else: swap(nums[mid], nums[high]); high -= 1    // don't advance mid
> ```

> [!info] Complexity
> **Time:** `O(n), one pass` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     void sortColors(vector<int>& nums) {
>         int low = 0, mid = 0, high = (int)nums.size() - 1;
>         while (mid <= high) {
>             if (nums[mid] == 0) swap(nums[low++], nums[mid++]);
>             else if (nums[mid] == 1) mid++;
>             else swap(nums[mid], nums[high--]);  // swapped-in value is unchecked
>         }
>     }
> };
> ```

---
[[035-longest-increasing-subsequence|← Prev]] · [[00-index|All Problems]] · [[037-word-ladder-i|Next →]]

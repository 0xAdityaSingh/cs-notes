---
number: 248
title: "Move Zeros to End"
difficulty: Basic
topics: [Arrays, Two Pointers]
tags: [dsa, arrays, two-pointers]
status: todo
---
# Move Zeros to End

<span class="badge basic">Basic</span> <span class="badge topic">Arrays</span> <span class="badge topic">Two Pointers</span>

> [!abstract] Problem
> Given an integer array `nums`, move all `0`s to the **end** while keeping the relative order of the non-zero elements. Do it **in place**.

## Examples

> [!example] Example 1
> **Input:** `nums = [0, 1, 0, 3, 12]`
> **Output:** `[1, 3, 12, 0, 0]`

> [!example] Example 2
> **Input:** `nums = [0]`
> **Output:** `[0]`

> [!example] Example 3
> **Input:** `nums = [1, 2, 0, 0, 3]`
> **Output:** `[1, 2, 3, 0, 0]`
> **Explanation:** Non-zero order `1, 2, 3` is kept.

## Constraints

- `1 <= nums.length <= 10^4`
- `-2^31 <= nums[i] <= 2^31 − 1`

## Hints

> [!tip]- Hint 1
> Copying the non-zero values into a new array and padding with zeros works, but uses extra space.

> [!tip]- Hint 2
> Keep a write pointer `w` for the next non-zero slot. Scan once: whenever `nums[i] != 0`, swap it into `nums[w]` and advance `w`.

## Brute Force

> [!note]- Pseudo Code
> ```
> temp = []
> for x in nums: if x != 0: temp.append(x)
> pad temp with zeros up to nums.length
> copy temp back into nums
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     void moveZeroes(vector<int>& nums) {
>         vector<int> temp;
>         for (int x : nums) if (x != 0) temp.push_back(x);
>         temp.resize(nums.size(), 0);  // zeros fill the rest
>         nums = temp;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> w = 0
> for i from 0 to n-1:
>     if nums[i] != 0:
>         swap(nums[w], nums[i])
>         w += 1
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     void moveZeroes(vector<int>& nums) {
>         int w = 0;  // next slot for a non-zero value
>         for (int i = 0; i < (int)nums.size(); i++)
>             if (nums[i] != 0) swap(nums[w++], nums[i]);
>     }
> };
> ```

---
[[247-populating-next-right-pointers-in-each-node|← Prev]] · [[00-index|All Problems]] · [[249-triangle|Next →]]

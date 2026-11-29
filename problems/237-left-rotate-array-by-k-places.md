---
number: 237
title: "Left Rotate Array by K Places"
difficulty: Core
topics: [Arrays]
tags: [dsa, arrays]
status: todo
---
# Left Rotate Array by K Places

<span class="badge core">Core</span> <span class="badge topic">Arrays</span>

> [!abstract] Problem
> Given an integer array `nums` and a non-negative integer `k`, rotate the array **to the left** by `k` positions, in place.
> - Rotating left by one moves the first element to the end.
> - `k` may be larger than the array length.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 2, 3, 4, 5, 6, 7]`, `k = 2`
> **Output:** `[3, 4, 5, 6, 7, 1, 2]`
> **Explanation:** The first two elements move to the back.

> [!example] Example 2
> **Input:** `nums = [3, 4, 1, 5]`, `k = 5`
> **Output:** `[4, 1, 5, 3]`
> **Explanation:** Rotating by 5 is the same as rotating by 5 mod 4 = 1.

> [!example] Example 3
> **Input:** `nums = [1]`, `k = 3`
> **Output:** `[1]`
> **Explanation:** A single element never moves.

## Constraints

- `1 <= nums.length <= 10^5`
- `-10^9 <= nums[i] <= 10^9`
- `0 <= k <= 10^9`

## Hints

> [!tip]- Hint 1
> Rotating by `k` is the same as rotating by `k % n`. Rotating one step at a time works but repeats a lot of shifting.

> [!tip]- Hint 2
> Use three reversals: reverse the first `k` elements, reverse the rest, then reverse the whole array.

## Brute Force

> [!note]- Pseudo Code
> ```
> k = k mod n
> repeat k times:
>     first = nums[0]
>     shift nums[1..n-1] one place left
>     nums[n-1] = first
> ```

> [!info] Complexity
> **Time:** `O(n · k)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     void rotateLeft(vector<int>& nums, int k) {
>         int n = nums.size();
>         k %= n;
>         while (k--) {
>             int first = nums[0];
>             for (int i = 1; i < n; i++) nums[i - 1] = nums[i];  // shift by one
>             nums[n - 1] = first;
>         }
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> k = k mod n
> reverse nums[0 .. k-1]
> reverse nums[k .. n-1]
> reverse nums[0 .. n-1]
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     void rotateLeft(vector<int>& nums, int k) {
>         int n = nums.size();
>         k %= n;
>         reverse(nums.begin(), nums.begin() + k);
>         reverse(nums.begin() + k, nums.end());
>         reverse(nums.begin(), nums.end());
>     }
> };
> ```

---
[[236-compare-version-numbers|← Prev]] · [[00-index|All Problems]] · [[238-network-delay-time|Next →]]

---
number: 261
title: "Max Consecutive Ones III"
difficulty: Core
topics: [Arrays, Sliding Window]
tags: [dsa, arrays, sliding-window]
status: todo
---
# Max Consecutive Ones III

<span class="badge core">Core</span> <span class="badge topic">Arrays</span> <span class="badge topic">Sliding Window</span>

> [!abstract] Problem
> Given a binary array `nums` and an integer `k`, return the length of the **longest run of consecutive `1`s** you can get if you may flip **at most `k`** zeros to ones.

## Examples

> [!example] Example 1
> **Input:** `nums = [1,1,1,0,0,0,1,1,1,1,0]`, `k = 2`
> **Output:** `6`
> **Explanation:** Flip the zeros at indices 5 and 10: `1,1,1,1,1,1` from index 5 to 10.

> [!example] Example 2
> **Input:** `nums = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1]`, `k = 3`
> **Output:** `10`
> **Explanation:** Flipping the zeros at indices 4, 5 and 9 gives ten 1s from index 2 to 11.

> [!example] Example 3
> **Input:** `nums = [0,0,0]`, `k = 0`
> **Output:** `0`
> **Explanation:** No flips allowed and there are no 1s.

## Constraints

- `1 <= nums.length <= 10^5`
- `nums[i]` is `0` or `1`
- `0 <= k <= nums.length`

## Hints

> [!tip]- Hint 1
> Rephrase it: find the longest subarray that contains **at most `k` zeros**.

> [!tip]- Hint 2
> Use a **sliding window**. Grow the right end; whenever the window holds more than `k` zeros, move the left end forward until it doesn't.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = 0
> for i from 0 to n-1:
>     zeros = 0
>     for j from i to n-1:
>         if nums[j] == 0: zeros += 1
>         if zeros > k: break
>         best = max(best, j - i + 1)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int longestOnes(vector<int>& nums, int k) {
>         int n = nums.size(), best = 0;
>         for (int i = 0; i < n; i++) {
>             int zeros = 0;
>             for (int j = i; j < n; j++) {
>                 zeros += nums[j] == 0;
>                 if (zeros > k) break;  // every longer window from i is invalid too
>                 best = max(best, j - i + 1);
>             }
>         }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> left = 0, zeros = 0, best = 0
> for right from 0 to n-1:
>     if nums[right] == 0: zeros += 1
>     while zeros > k:
>         if nums[left] == 0: zeros -= 1
>         left += 1
>     best = max(best, right - left + 1)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int longestOnes(vector<int>& nums, int k) {
>         int left = 0, zeros = 0, best = 0;
>         for (int right = 0; right < (int)nums.size(); right++) {
>             zeros += nums[right] == 0;
>             while (zeros > k) zeros -= nums[left++] == 0;  // shrink until valid
>             best = max(best, right - left + 1);
>         }
>         return best;
>     }
> };
> ```

---
[[260-delete-the-middle-node-in-ll|← Prev]] · [[00-index|All Problems]] · [[262-number-of-provinces|Next →]]

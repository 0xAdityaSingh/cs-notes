---
number: 213
title: "Maximum Consecutive Ones"
difficulty: Basic
topics: [Arrays]
tags: [dsa, arrays]
status: todo
---
# Maximum Consecutive Ones

<span class="badge basic">Basic</span> <span class="badge topic">Arrays</span>

> [!abstract] Problem
> Given a binary array `nums`, return the length of the **longest run of consecutive 1s**.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 1, 0, 1, 1, 1]`
> **Output:** `3`
> **Explanation:** The last three elements.

> [!example] Example 2
> **Input:** `nums = [1, 0, 1, 1, 0, 1]`
> **Output:** `2`

> [!example] Example 3
> **Input:** `nums = [0, 0]`
> **Output:** `0`
> **Explanation:** No 1s at all.

## Constraints

- `1 <= nums.length <= 10^5`
- `nums[i]` is `0` or `1`

## Hints

> [!tip]- Hint 1
> For each starting index you could count how far the 1s go, but that recounts the same run many times.

> [!tip]- Hint 2
> Scan once with a running `count`: add 1 on a 1, reset to 0 on a 0, and remember the largest `count` seen.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = 0
> for i from 0 to n-1:
>     len = 0
>     while i + len < n and nums[i + len] == 1: len += 1
>     best = max(best, len)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int findMaxConsecutiveOnes(vector<int>& nums) {
>         int n = nums.size(), best = 0;
>         for (int i = 0; i < n; i++) {
>             int len = 0;
>             while (i + len < n && nums[i + len] == 1) len++;  // recount from every start
>             best = max(best, len);
>         }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> best = 0, count = 0
> for x in nums:
>     if x == 1: count += 1, best = max(best, count)
>     else: count = 0
> return best
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int findMaxConsecutiveOnes(vector<int>& nums) {
>         int best = 0, count = 0;
>         for (int x : nums) {
>             count = x == 1 ? count + 1 : 0;  // a 0 breaks the run
>             best = max(best, count);
>         }
>         return best;
>     }
> };
> ```

---
[[212-kosarajus-algorithm|← Prev]] · [[00-index|All Problems]] · [[214-shortest-path-to-get-food|Next →]]

---
number: 285
title: "Maximum Product of Three Numbers"
difficulty: Basic
topics: [Arrays, Sorting]
tags: [dsa, arrays, sorting]
status: todo
---
# Maximum Product of Three Numbers

<span class="badge basic">Basic</span> <span class="badge topic">Arrays</span> <span class="badge topic">Sorting</span>

> [!abstract] Problem
> Given an integer array `nums`, find **three numbers** whose product is the largest and return that product.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 2, 3]`
> **Output:** `6`

> [!example] Example 2
> **Input:** `nums = [-100, -98, -1, 2, 3, 4]`
> **Output:** `39200`
> **Explanation:** The two most negative numbers times the largest: `-100 × -98 × 4`.

> [!example] Example 3
> **Input:** `nums = [-1, -2, -3]`
> **Output:** `-6`
> **Explanation:** All negative: pick the three closest to zero.

## Constraints

- `3 <= nums.length <= 10^4`
- `-1000 <= nums[i] <= 1000`

## Hints

> [!tip]- Hint 1
> Trying every triple works but is O(n³). Which numbers can possibly be part of the best triple?

> [!tip]- Hint 2
> The answer is either the **three largest** numbers, or the **two smallest** (most negative) times the largest. Track those five values in one pass.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = -infinity
> for i < j < k:
>     best = max(best, nums[i] * nums[j] * nums[k])
> return best
> ```

> [!info] Complexity
> **Time:** `O(n³)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maximumProduct(vector<int>& nums) {
>         int n = nums.size(), best = INT_MIN;
>         for (int i = 0; i < n; i++)
>             for (int j = i + 1; j < n; j++)
>                 for (int k = j + 1; k < n; k++)
>                     best = max(best, nums[i] * nums[j] * nums[k]);
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> max1 >= max2 >= max3 = the three largest, min1 <= min2 = the two smallest (one pass)
> return max(max1 * max2 * max3, min1 * min2 * max1)
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maximumProduct(vector<int>& nums) {
>         int max1 = INT_MIN, max2 = INT_MIN, max3 = INT_MIN, min1 = INT_MAX, min2 = INT_MAX;
>         for (int x : nums) {
>             if (x > max1) { max3 = max2; max2 = max1; max1 = x; }
>             else if (x > max2) { max3 = max2; max2 = x; }
>             else if (x > max3) max3 = x;
>             if (x < min1) { min2 = min1; min1 = x; }
>             else if (x < min2) min2 = x;
>         }
>         return max(max1 * max2 * max3, min1 * min2 * max1);  // two negatives can beat three positives
>     }
> };
> ```

---
[[284-making-a-large-island|← Prev]] · [[00-index|All Problems]] · [[286-minimum-falling-path-sum|Next →]]

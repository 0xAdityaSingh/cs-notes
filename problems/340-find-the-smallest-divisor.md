---
number: 340
title: "Find the Smallest Divisor"
difficulty: Core
topics: [Binary Search]
tags: [dsa, binary-search]
status: todo
---
# Find the Smallest Divisor

<span class="badge core">Core</span> <span class="badge topic">Binary Search</span>

> [!abstract] Problem
> Given an array `nums` and an integer `threshold`, choose a positive integer `divisor`. Divide every element by it, **rounding each result up**, and add the results.
>
> Return the **smallest** divisor for which that sum is **at most** `threshold`.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 2, 5, 9]`, `threshold = 6`
> **Output:** `5`
> **Explanation:** With 5: `1 + 1 + 1 + 2 = 5 <= 6`. With 4: `1 + 1 + 2 + 3 = 7 > 6`.

> [!example] Example 2
> **Input:** `nums = [44, 22, 33, 11, 1]`, `threshold = 5`
> **Output:** `44`
> **Explanation:** Each element must contribute exactly 1, so the divisor must be at least the maximum.

> [!example] Example 3
> **Input:** `nums = [21212, 10101, 12121]`, `threshold = 1000000`
> **Output:** `1`
> **Explanation:** Even dividing by 1 keeps the sum under the threshold.

## Constraints

- `1 <= nums.length <= 5 * 10^4`
- `1 <= nums[i] <= 10^6`
- `nums.length <= threshold <= 10^6`

## Hints

> [!tip]- Hint 1
> The sum only goes **down** (or stays the same) as the divisor grows, and divisor `max(nums)` always works. So the answer lies in `[1, max(nums)]`.

> [!tip]- Hint 2
> Because the check is monotonic, **binary search** the divisor: if `sum(ceil(x / d)) <= threshold`, try smaller; otherwise go larger.

## Brute Force

> [!note]- Pseudo Code
> ```
> for d from 1 to max(nums):
>     if sum of ceil(x / d) <= threshold: return d
> ```

> [!info] Complexity
> **Time:** `O(n · max(nums))` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int smallestDivisor(vector<int>& nums, int threshold) {
>         int hi = *max_element(nums.begin(), nums.end());
>         for (int d = 1; d <= hi; d++) {
>             long long sum = 0;
>             for (int x : nums) sum += (x + d - 1) / d;  // ceil(x / d)
>             if (sum <= threshold) return d;
>         }
>         return hi;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> lo = 1, hi = max(nums)
> while lo < hi:
>     mid = (lo + hi) / 2
>     if sum of ceil(x / mid) <= threshold: hi = mid
>     else: lo = mid + 1
> return lo
> ```

> [!info] Complexity
> **Time:** `O(n · log(max(nums)))` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int smallestDivisor(vector<int>& nums, int threshold) {
>         int lo = 1, hi = *max_element(nums.begin(), nums.end());
>         while (lo < hi) {
>             int mid = lo + (hi - lo) / 2;
>             long long sum = 0;
>             for (int x : nums) sum += (x + mid - 1) / mid;
>             if (sum <= threshold) hi = mid;  // mid works; look for something smaller
>             else lo = mid + 1;
>         }
>         return lo;
>     }
> };
> ```

---
[[339-analyze-user-website-visit-pattern|← Prev]] · [[00-index|All Problems]] · [[341-largest-odd-number-in-a-string|Next →]]

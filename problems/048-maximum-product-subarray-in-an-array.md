---
number: 48
title: "Maximum Product Subarray in an Array"
difficulty: Core
topics: [Arrays, Dynamic Programming]
tags: [dsa, arrays, dynamic-programming]
status: todo
---
# Maximum Product Subarray in an Array

<span class="badge core">Core</span> <span class="badge topic">Arrays</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> Given an integer array `nums`, find the contiguous non-empty subarray with the **largest product** and return that product.

## Examples

> [!example] Example 1
> **Input:** `nums = [2, 3, -2, 4]`
> **Output:** `6`
> **Explanation:** `[2, 3]`.

> [!example] Example 2
> **Input:** `nums = [-2, 0, -1]`
> **Output:** `0`
> **Explanation:** `[-2, -1]` isn't contiguous.

> [!example] Example 3
> **Input:** `nums = [-2, 3, -4]`
> **Output:** `24`
> **Explanation:** Two negatives make a positive.

## Constraints

- `1 <= nums.length <= 2 * 10^4`
- `-10 <= nums[i] <= 10`
- Every subarray product fits in a 32-bit integer.

## Hints

> [!tip]- Hint 1
> Unlike sums, a very negative product can become the best one after multiplying by another negative.

> [!tip]- Hint 2
> Track **both** the maximum and minimum product of subarrays ending at `i`. A negative `nums[i]` swaps their roles.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = -infinity
> for i from 0 to n-1:
>     product = 1
>     for j from i to n-1:
>         product *= nums[j]
>         best = max(best, product)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maxProduct(vector<int>& nums) {
>         int n = nums.size(), best = INT_MIN;
>         for (int i = 0; i < n; i++) {
>             int product = 1;
>             for (int j = i; j < n; j++) {  // every subarray starting at i
>                 product *= nums[j];
>                 best = max(best, product);
>             }
>         }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> maxEnd = nums[0], minEnd = nums[0], best = nums[0]
> for i from 1 to n-1:
>     x = nums[i]
>     if x < 0: swap(maxEnd, minEnd)
>     maxEnd = max(x, maxEnd * x)
>     minEnd = min(x, minEnd * x)
>     best = max(best, maxEnd)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maxProduct(vector<int>& nums) {
>         int maxEnd = nums[0], minEnd = nums[0], best = nums[0];
>         for (int i = 1; i < (int)nums.size(); i++) {
>             int x = nums[i];
>             if (x < 0) swap(maxEnd, minEnd);  // negative flips largest and smallest
>             maxEnd = max(x, maxEnd * x);
>             minEnd = min(x, minEnd * x);
>             best = max(best, maxEnd);
>         }
>         return best;
>     }
> };
> ```

---
[[047-clone-graph|← Prev]] · [[00-index|All Problems]] · [[049-string-to-integer-atoi|Next →]]

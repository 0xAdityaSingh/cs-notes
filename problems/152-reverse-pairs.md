---
number: 152
title: "Reverse Pairs"
difficulty: Pro
topics: [Arrays, Divide and Conquer]
tags: [dsa, arrays, divide-and-conquer]
status: todo
---
# Reverse Pairs

<span class="badge pro">Pro</span> <span class="badge topic">Arrays</span> <span class="badge topic">Divide and Conquer</span>

> [!abstract] Problem
> Given an integer array `nums`, return the number of **reverse pairs**: pairs `(i, j)` with `i < j` and `nums[i] > 2 * nums[j]`.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 3, 2, 3, 1]`
> **Output:** `2`
> **Explanation:** `(1, 4)`: 3 > 2·1 and `(3, 4)`: 3 > 2·1.

> [!example] Example 2
> **Input:** `nums = [2, 4, 3, 5, 1]`
> **Output:** `3`
> **Explanation:** `(1, 4)`, `(2, 4)`, `(3, 4)`.

> [!example] Example 3
> **Input:** `nums = [5]`
> **Output:** `0`
> **Explanation:** One element has no pairs.

## Constraints

- `1 <= nums.length <= 5 * 10^4`
- `-2^31 <= nums[i] <= 2^31 - 1`

## Hints

> [!tip]- Hint 1
> Checking every pair is O(n²). Also note that `2 * nums[j]` can overflow a 32-bit int: use 64-bit arithmetic.

> [!tip]- Hint 2
> Use **merge sort**. Before merging two sorted halves, count pairs with one pointer per half: for each `i` in the left half, advance `j` in the right half while `left[i] > 2 * right[j]`. Because both halves are sorted, `j` never moves back.

## Brute Force

> [!note]- Pseudo Code
> ```
> count = 0
> for i from 0 to n-1:
>     for j from i+1 to n-1:
>         if nums[i] > 2 * nums[j]: count += 1      // 64-bit compare
> return count
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int reversePairs(vector<int>& nums) {
>         int n = nums.size(), count = 0;
>         for (int i = 0; i < n; i++)
>             for (int j = i + 1; j < n; j++)
>                 if ((long long)nums[i] > 2LL * nums[j]) count++;  // avoid overflow
>         return count;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> sortCount(lo, hi):
>     if lo >= hi: return 0
>     mid = (lo + hi) / 2
>     c = sortCount(lo, mid) + sortCount(mid+1, hi)
>     j = mid + 1
>     for i from lo to mid:
>         while j <= hi and nums[i] > 2 * nums[j]: j += 1
>         c += j - (mid + 1)
>     merge the two sorted halves
>     return c
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     int sortCount(vector<int>& a, vector<int>& tmp, int lo, int hi) {
>         if (lo >= hi) return 0;
>         int mid = lo + (hi - lo) / 2;
>         int c = sortCount(a, tmp, lo, mid) + sortCount(a, tmp, mid + 1, hi);
>         for (int i = lo, j = mid + 1; i <= mid; i++) {  // both halves sorted: j only moves forward
>             while (j <= hi && (long long)a[i] > 2LL * a[j]) j++;
>             c += j - (mid + 1);
>         }
>         merge(a.begin() + lo, a.begin() + mid + 1, a.begin() + mid + 1, a.begin() + hi + 1, tmp.begin() + lo);
>         copy(tmp.begin() + lo, tmp.begin() + hi + 1, a.begin() + lo);
>         return c;
>     }
> public:
>     int reversePairs(vector<int>& nums) {
>         vector<int> tmp(nums.size());
>         return sortCount(nums, tmp, 0, (int)nums.size() - 1);
>     }
> };
> ```

---
[[151-best-time-to-buy-and-sell-stock-ii|← Prev]] · [[00-index|All Problems]] · [[153-generate-parentheses|Next →]]

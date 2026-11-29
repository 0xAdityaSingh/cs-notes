---
number: 131
title: "Count Inversions"
difficulty: Pro
topics: [Arrays, Divide and Conquer]
tags: [dsa, arrays, divide-and-conquer]
status: todo
---
# Count Inversions

<span class="badge pro">Pro</span> <span class="badge topic">Arrays</span> <span class="badge topic">Divide and Conquer</span>

> [!abstract] Problem
> Given an array `nums`, count the **inversions**: pairs of indices `(i, j)` with `i < j` and `nums[i] > nums[j]`.
> - The count measures how far the array is from sorted.
> - The answer can exceed 32 bits, so return a 64-bit integer.

## Examples

> [!example] Example 1
> **Input:** `nums = [2, 3, 7, 1, 3, 5]`
> **Output:** `5`
> **Explanation:** Pairs: (2,1), (3,1), (7,1), (7,3), (7,5).

> [!example] Example 2
> **Input:** `nums = [-10, -5, 6, 11, 15, 17]`
> **Output:** `0`
> **Explanation:** Already sorted.

> [!example] Example 3
> **Input:** `nums = [9, 5, 4, 2]`
> **Output:** `6`
> **Explanation:** Strictly decreasing: every pair is an inversion, 4·3/2 = 6.

## Constraints

- `1 <= nums.length <= 10^5`
- `-10^4 <= nums[i] <= 10^4`

## Hints

> [!tip]- Hint 1
> Checking every pair is O(n²). Where else do you compare elements from the left half with elements from the right half?

> [!tip]- Hint 2
> In **merge sort**, when you take `right[j]` before `left[i]` during the merge, `right[j]` is smaller than every remaining element of the left half: that's `mid - i + 1` inversions at once.

## Brute Force

> [!note]- Pseudo Code
> ```
> count = 0
> for i from 0 to n-1:
>     for j from i+1 to n-1:
>         if nums[i] > nums[j]: count += 1
> return count
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     long long numberOfInversions(vector<int> nums) {
>         long long count = 0;
>         int n = nums.size();
>         for (int i = 0; i < n; i++)
>             for (int j = i + 1; j < n; j++)
>                 if (nums[i] > nums[j]) count++;  // check every pair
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
>     merge the two sorted halves; whenever right[j] < left[i]:
>         c += (mid - i + 1)          // right[j] is smaller than all remaining left elements
>     return c
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     long long sortCount(vector<int>& a, vector<int>& tmp, int lo, int hi) {
>         if (lo >= hi) return 0;
>         int mid = lo + (hi - lo) / 2;
>         long long c = sortCount(a, tmp, lo, mid) + sortCount(a, tmp, mid + 1, hi);
>         int i = lo, j = mid + 1, k = lo;
>         while (i <= mid && j <= hi) {
>             if (a[i] <= a[j]) tmp[k++] = a[i++];
>             else { c += mid - i + 1; tmp[k++] = a[j++]; }  // a[j] beats all of a[i..mid]
>         }
>         while (i <= mid) tmp[k++] = a[i++];
>         while (j <= hi) tmp[k++] = a[j++];
>         for (int t = lo; t <= hi; t++) a[t] = tmp[t];
>         return c;
>     }
> public:
>     long long numberOfInversions(vector<int> nums) {
>         vector<int> tmp(nums.size());
>         return sortCount(nums, tmp, 0, (int)nums.size() - 1);
>     }
> };
> ```

---
[[130-morris-preorder-traversal|← Prev]] · [[00-index|All Problems]] · [[132-find-the-mst-weight|Next →]]

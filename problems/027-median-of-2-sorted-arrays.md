---
number: 27
title: "Median of 2 Sorted Arrays"
difficulty: Pro
topics: [Binary Search]
tags: [dsa, binary-search]
status: todo
---
# Median of 2 Sorted Arrays

<span class="badge pro">Pro</span> <span class="badge topic">Binary Search</span>

> [!abstract] Problem
> Given two sorted arrays `nums1` (size `m`) and `nums2` (size `n`), return the **median** of the two arrays combined.

## Examples

> [!example] Example 1
> **Input:** `nums1 = [1, 3]`, `nums2 = [2]`
> **Output:** `2.0`
> **Explanation:** Merged: `[1, 2, 3]`.

> [!example] Example 2
> **Input:** `nums1 = [1, 2]`, `nums2 = [3, 4]`
> **Output:** `2.5`
> **Explanation:** Merged: `[1, 2, 3, 4]`, median `(2 + 3) / 2`.

> [!example] Example 3
> **Input:** `nums1 = []`, `nums2 = [5]`
> **Output:** `5.0`

## Constraints

- `0 <= m, n <= 1000`
- `1 <= m + n <= 2000`
- `-10^6 <= nums1[i], nums2[i] <= 10^6`

## Hints

> [!tip]- Hint 1
> Merging like in merge sort gives the median in O(m + n). Can you find the split point without merging?

> [!tip]- Hint 2
> Binary search on how many elements to take from the **smaller** array for the left half. A split is correct when `left1 <= right2` and `left2 <= right1`.

## Brute Force

> [!note]- Pseudo Code
> ```
> merged = merge nums1 and nums2 (two pointers)
> total = m + n
> if total is odd: return merged[total / 2]
> return (merged[total/2 - 1] + merged[total/2]) / 2
> ```

> [!info] Complexity
> **Time:** `O(m + n)` · **Space:** `O(m + n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     double findMedianSortedArrays(vector<int>& nums1, vector<int>& nums2) {
>         vector<int> merged;
>         int i = 0, j = 0;
>         while (i < (int)nums1.size() || j < (int)nums2.size()) {
>             if (j == (int)nums2.size() || (i < (int)nums1.size() && nums1[i] <= nums2[j]))
>                 merged.push_back(nums1[i++]);
>             else
>                 merged.push_back(nums2[j++]);
>         }
>         int t = merged.size();
>         return t % 2 ? merged[t / 2] : (merged[t / 2 - 1] + merged[t / 2]) / 2.0;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> make nums1 the smaller array (size m)
> half = (m + n + 1) / 2
> lo = 0, hi = m
> while lo <= hi:
>     cut1 = (lo + hi) / 2,  cut2 = half - cut1
>     l1 = nums1[cut1-1] or -inf,  r1 = nums1[cut1] or +inf
>     l2 = nums2[cut2-1] or -inf,  r2 = nums2[cut2] or +inf
>     if l1 <= r2 and l2 <= r1:
>         if (m + n) odd: return max(l1, l2)
>         return (max(l1, l2) + min(r1, r2)) / 2
>     if l1 > r2: hi = cut1 - 1
>     else: lo = cut1 + 1
> ```

> [!info] Complexity
> **Time:** `O(log(min(m, n)))` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     double findMedianSortedArrays(vector<int>& nums1, vector<int>& nums2) {
>         if (nums1.size() > nums2.size()) return findMedianSortedArrays(nums2, nums1);
>         int m = nums1.size(), n = nums2.size(), half = (m + n + 1) / 2;
>         int lo = 0, hi = m;
>         while (lo <= hi) {
>             int cut1 = (lo + hi) / 2, cut2 = half - cut1;  // elements taken into the left half
>             int l1 = cut1 ? nums1[cut1 - 1] : INT_MIN, r1 = cut1 < m ? nums1[cut1] : INT_MAX;
>             int l2 = cut2 ? nums2[cut2 - 1] : INT_MIN, r2 = cut2 < n ? nums2[cut2] : INT_MAX;
>             if (l1 <= r2 && l2 <= r1) {
>                 if ((m + n) % 2) return max(l1, l2);
>                 return (max(l1, l2) + (double)min(r1, r2)) / 2.0;
>             }
>             if (l1 > r2) hi = cut1 - 1;
>             else lo = cut1 + 1;
>         }
>         return 0.0;  // unreachable for valid input
>     }
> };
> ```

---
[[026-combination-sum|← Prev]] · [[00-index|All Problems]] · [[028-course-schedule-i|Next →]]

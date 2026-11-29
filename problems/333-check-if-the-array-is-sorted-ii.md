---
number: 333
title: "Check if the Array is Sorted II"
difficulty: Basic
topics: [Recursion & Backtracking, Arrays]
tags: [dsa, recursion-backtracking, arrays]
status: todo
---
# Check if the Array is Sorted II

<span class="badge basic">Basic</span> <span class="badge topic">Recursion & Backtracking</span> <span class="badge topic">Arrays</span>

> [!abstract] Problem
> Given an array `nums`, return `true` if it's sorted in **non-decreasing** order (equal neighbours are allowed), otherwise `false`. Solve it recursively: the array is sorted if its first pair is in order and the rest of the array is sorted.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 2, 2, 3]`
> **Output:** `true`
> **Explanation:** Equal neighbours are fine.

> [!example] Example 2
> **Input:** `nums = [3, 1, 2]`
> **Output:** `false`
> **Explanation:** `3 > 1`.

> [!example] Example 3
> **Input:** `nums = [5]`
> **Output:** `true`
> **Explanation:** A single element is sorted.

## Constraints

- `1 <= nums.length <= 10^4`
- `-10^9 <= nums[i] <= 10^9`

## Hints

> [!tip]- Hint 1
> Base case: an array of length 0 or 1 is sorted.

> [!tip]- Hint 2
> Recursive case: `sorted(i) = nums[i] <= nums[i+1] && sorted(i+1)`. Stop at the first pair that's out of order.

## Brute Force

> [!note]- Pseudo Code
> ```
> copy = sorted copy of nums
> return copy == nums
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isSorted(vector<int>& nums) {
>         vector<int> copy = nums;
>         sort(copy.begin(), copy.end());  // sort, then compare
>         return copy == nums;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> check(i):
>     if i >= n - 1: return true
>     if nums[i] > nums[i + 1]: return false
>     return check(i + 1)
> return check(0)
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n) recursion (a loop does it in O(1))`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     bool check(const vector<int>& a, int i) {
>         if (i >= (int)a.size() - 1) return true;  // 0 or 1 elements left
>         if (a[i] > a[i + 1]) return false;
>         return check(a, i + 1);
>     }
> public:
>     bool isSorted(vector<int>& nums) { return check(nums, 0); }
> };
> ```

---
[[332-binary-tree-vertical-order-traversal|← Prev]] · [[00-index|All Problems]] · [[334-paint-house|Next →]]

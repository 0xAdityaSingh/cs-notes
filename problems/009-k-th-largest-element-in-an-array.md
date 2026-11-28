---
number: 9
title: "K-th Largest Element in an Array"
difficulty: Pro
topics: [Heaps, Sorting]
tags: [dsa, heaps, sorting]
status: todo
---
# K-th Largest Element in an Array

<span class="badge pro">Pro</span> <span class="badge topic">Heaps</span> <span class="badge topic">Sorting</span>

> [!abstract] Problem
> Given an integer array `nums` and an integer `k`, return the **k-th largest** element in sorted order (not the k-th distinct).

## Examples

> [!example] Example 1
> **Input:** `nums = [3, 2, 1, 5, 6, 4]`, `k = 2`
> **Output:** `5`
> **Explanation:** Sorted descending: `6, 5, ...`.

> [!example] Example 2
> **Input:** `nums = [3, 2, 3, 1, 2, 4, 5, 5, 6]`, `k = 4`
> **Output:** `4`
> **Explanation:** Descending: `6, 5, 5, 4, ...`; duplicates count.

> [!example] Example 3
> **Input:** `nums = [1]`, `k = 1`
> **Output:** `1`
> **Explanation:** Only one element.

## Constraints

- `1 <= k <= nums.length <= 10^5`
- `-10^4 <= nums[i] <= 10^4`

## Hints

> [!tip]- Hint 1
> Sorting the whole array works, but you only care about the top `k` elements.

> [!tip]- Hint 2
> Keep a **min-heap of size k**. Push each number and pop when the size exceeds `k`. The heap's top is the answer.

## Brute Force

> [!note]- Pseudo Code
> ```
> sort nums in descending order
> return nums[k - 1]
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(1) extra (in-place sort)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int findKthLargest(vector<int>& nums, int k) {
>         sort(nums.begin(), nums.end(), greater<int>());
>         return nums[k - 1];
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> heap = empty min-heap
> for x in nums:
>     heap.push(x)
>     if heap.size > k: heap.pop()   // drop the smallest
> return heap.top
> ```

> [!info] Complexity
> **Time:** `O(n log k)` · **Space:** `O(k)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int findKthLargest(vector<int>& nums, int k) {
>         priority_queue<int, vector<int>, greater<int>> heap;  // min-heap of the k largest so far
>         for (int x : nums) {
>             heap.push(x);
>             if ((int)heap.size() > k) heap.pop();
>         }
>         return heap.top();
>     }
> };
> ```

---
[[008-trapping-rainwater|← Prev]] · [[00-index|All Problems]] · [[010-merge-intervals|Next →]]

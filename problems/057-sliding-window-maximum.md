---
number: 57
title: "Sliding Window Maximum"
difficulty: Pro
topics: [Stack & Queues, Sliding Window]
tags: [dsa, stack-queues, sliding-window]
status: todo
---
# Sliding Window Maximum

<span class="badge pro">Pro</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Sliding Window</span>

> [!abstract] Problem
> Given an integer array `nums` and a window size `k`, slide the window from the left end to the right end one step at a time. Return the **maximum** of each window.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 3, -1, -3, 5, 3, 6, 7]`, `k = 3`
> **Output:** `[3, 3, 5, 5, 6, 7]`
> **Explanation:** Windows: `[1,3,-1]`, `[3,-1,-3]`, `[-1,-3,5]`, `[-3,5,3]`, `[5,3,6]`, `[3,6,7]`.

> [!example] Example 2
> **Input:** `nums = [9, 8, 7]`, `k = 2`
> **Output:** `[9, 8]`
> **Explanation:** A decreasing array: the maximum is always the window's first element.

> [!example] Example 3
> **Input:** `nums = [1]`, `k = 1`
> **Output:** `[1]`

## Constraints

- `1 <= nums.length <= 10^5`
- `-10^4 <= nums[i] <= 10^4`
- `1 <= k <= nums.length`

## Hints

> [!tip]- Hint 1
> Scanning each window costs O(k), giving O(n·k) overall. Notice that a smaller number to the **left** of a bigger one can never be a window maximum again.

> [!tip]- Hint 2
> Keep a **deque of indices** whose values are decreasing. Before pushing `i`, pop smaller values from the back; pop the front once it falls out of the window. The front is always the current maximum.

## Brute Force

> [!note]- Pseudo Code
> ```
> result = []
> for i from 0 to n - k:
>     result.append(max of nums[i .. i+k-1])
> return result
> ```

> [!info] Complexity
> **Time:** `O(n · k)` · **Space:** `O(1) extra`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> maxSlidingWindow(vector<int>& nums, int k) {
>         vector<int> result;
>         for (int i = 0; i + k <= (int)nums.size(); i++)
>             result.push_back(*max_element(nums.begin() + i, nums.begin() + i + k));  // rescan each window
>         return result;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dq = empty deque of indices (values decreasing front to back)
> for i from 0 to n-1:
>     if dq.front == i - k: pop front             // out of the window
>     while dq not empty and nums[dq.back] <= nums[i]: pop back
>     push i at back
>     if i >= k - 1: result.append(nums[dq.front])
> return result
> ```

> [!info] Complexity
> **Time:** `O(n): each index is pushed and popped once` · **Space:** `O(k)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> maxSlidingWindow(vector<int>& nums, int k) {
>         deque<int> dq;  // indices, values decreasing
>         vector<int> result;
>         for (int i = 0; i < (int)nums.size(); i++) {
>             if (!dq.empty() && dq.front() == i - k) dq.pop_front();
>             while (!dq.empty() && nums[dq.back()] <= nums[i]) dq.pop_back();  // can never be a max again
>             dq.push_back(i);
>             if (i >= k - 1) result.push_back(nums[dq.front()]);
>         }
>         return result;
>     }
> };
> ```

---
[[056-right-left-view-of-bt|← Prev]] · [[00-index|All Problems]] · [[058-course-schedule-ii|Next →]]

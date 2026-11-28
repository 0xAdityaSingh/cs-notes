---
number: 8
title: "Trapping Rainwater"
difficulty: Pro
topics: [Stack & Queues, Two Pointers]
tags: [dsa, stack-queues, two-pointers]
status: todo
---
# Trapping Rainwater

<span class="badge pro">Pro</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Two Pointers</span>

> [!abstract] Problem
> Given `n` non-negative integers representing an elevation map where each bar has width `1`, compute how much **water it can trap** after raining.

## Examples

> [!example] Example 1
> **Input:** `height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]`
> **Output:** `6`
> **Explanation:** Water sits in the dips between taller bars.

> [!example] Example 2
> **Input:** `height = [4, 2, 0, 3, 2, 5]`
> **Output:** `9`
> **Explanation:** Bars 4 and 5 form the walls: `2 + 4 + 1 + 2 = 9`.

> [!example] Example 3
> **Input:** `height = [3, 2, 1]`
> **Output:** `0`
> **Explanation:** Strictly decreasing, so water runs off.

## Constraints

- `1 <= n <= 2 * 10^4`
- `0 <= height[i] <= 10^5`

## Hints

> [!tip]- Hint 1
> Water above bar `i` is `min(tallest bar on its left, tallest bar on its right) - height[i]` (never negative).

> [!tip]- Hint 2
> Precompute prefix max and suffix max arrays, or use **two pointers**: always move the side with the smaller max, since that side's water level is already decided.

## Brute Force

> [!note]- Pseudo Code
> ```
> total = 0
> for i from 0 to n-1:
>     leftMax  = max of height[0..i]
>     rightMax = max of height[i..n-1]
>     total += min(leftMax, rightMax) - height[i]
> return total
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int trap(vector<int>& height) {
>         int n = height.size(), total = 0;
>         for (int i = 0; i < n; i++) {
>             int leftMax = 0, rightMax = 0;
>             for (int j = 0; j <= i; j++) leftMax = max(leftMax, height[j]);
>             for (int j = i; j < n; j++) rightMax = max(rightMax, height[j]);
>             total += min(leftMax, rightMax) - height[i];
>         }
>         return total;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> left = 0, right = n - 1
> leftMax = 0, rightMax = 0, total = 0
> while left < right:
>     if height[left] <= height[right]:
>         leftMax = max(leftMax, height[left])
>         total += leftMax - height[left]
>         left += 1
>     else:
>         rightMax = max(rightMax, height[right])
>         total += rightMax - height[right]
>         right -= 1
> return total
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int trap(vector<int>& height) {
>         int left = 0, right = (int)height.size() - 1;
>         int leftMax = 0, rightMax = 0, total = 0;
>         while (left < right) {
>             // the shorter side is bounded by its own max
>             if (height[left] <= height[right]) {
>                 leftMax = max(leftMax, height[left]);
>                 total += leftMax - height[left++];
>             } else {
>                 rightMax = max(rightMax, height[right]);
>                 total += rightMax - height[right--];
>             }
>         }
>         return total;
>     }
> };
> ```

---
[[007-climbing-stairs|← Prev]] · [[00-index|All Problems]] · [[009-k-th-largest-element-in-an-array|Next →]]

---
number: 59
title: "Find the Duplicate Number"
difficulty: Core
topics: [Arrays, Two Pointers]
tags: [dsa, arrays, two-pointers]
status: todo
---
# Find the Duplicate Number

<span class="badge core">Core</span> <span class="badge topic">Arrays</span> <span class="badge topic">Two Pointers</span>

> [!abstract] Problem
> An array `nums` holds `n + 1` integers, each in the range `[1, n]`. Exactly **one** value appears more than once (it may repeat many times). Return that value.
> - Don't modify the array.
> - Use only **O(1)** extra space.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 3, 4, 2, 2]`
> **Output:** `2`

> [!example] Example 2
> **Input:** `nums = [3, 1, 3, 4, 2]`
> **Output:** `3`

> [!example] Example 3
> **Input:** `nums = [3, 3, 3, 3, 3]`
> **Output:** `3`
> **Explanation:** The duplicate can appear more than twice.

## Constraints

- `1 <= n <= 10^5`
- `nums.length == n + 1`
- `1 <= nums[i] <= n`
- Exactly one value is repeated.

## Hints

> [!tip]- Hint 1
> Comparing every pair finds the duplicate in O(n²) time with O(1) space. Can you use the fact that values are valid indices?

> [!tip]- Hint 2
> Treat the array as a linked list where index `i` points to `nums[i]`. The duplicate value is where two arrows meet, which is the **entrance of a cycle**. Find it with Floyd's tortoise and hare.

## Brute Force

> [!note]- Pseudo Code
> ```
> for i from 0 to n:
>     for j from i+1 to n:
>         if nums[i] == nums[j]: return nums[i]
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int findDuplicate(vector<int>& nums) {
>         int n = nums.size();
>         for (int i = 0; i < n; i++)
>             for (int j = i + 1; j < n; j++)  // compare every pair
>                 if (nums[i] == nums[j]) return nums[i];
>         return -1;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> slow = nums[0], fast = nums[nums[0]]
> while slow != fast:                // phase 1: meet inside the cycle
>     slow = nums[slow]
>     fast = nums[nums[fast]]
> slow = 0
> while slow != fast:                // phase 2: walk to the cycle entrance
>     slow = nums[slow]
>     fast = nums[fast]
> return slow
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int findDuplicate(vector<int>& nums) {
>         int slow = nums[0], fast = nums[nums[0]];
>         while (slow != fast) {  // index i -> nums[i] forms a list with a cycle
>             slow = nums[slow];
>             fast = nums[nums[fast]];
>         }
>         slow = 0;
>         while (slow != fast) {  // both now step once: they meet at the cycle entrance
>             slow = nums[slow];
>             fast = nums[fast];
>         }
>         return slow;
>     }
> };
> ```

---
[[058-course-schedule-ii|← Prev]] · [[00-index|All Problems]] · [[060-maximum-profit-in-job-scheduling|Next →]]

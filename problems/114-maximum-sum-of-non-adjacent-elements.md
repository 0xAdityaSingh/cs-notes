---
number: 114
title: "Maximum Sum of Non-Adjacent Elements"
difficulty: Core
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Maximum Sum of Non-Adjacent Elements

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> Given an array `nums`, choose a subset of elements such that **no two chosen elements are adjacent** in the array. Return the **maximum possible sum**.

## Examples

> [!example] Example 1
> **Input:** `nums = [2, 1, 4, 9]`
> **Output:** `11`
> **Explanation:** Pick `2` and `9`.

> [!example] Example 2
> **Input:** `nums = [2, 7, 9, 3, 1]`
> **Output:** `12`
> **Explanation:** Pick `2`, `9` and `1`.

> [!example] Example 3
> **Input:** `nums = [5]`
> **Output:** `5`
> **Explanation:** A single element is its own best choice.

## Constraints

- `1 <= nums.length <= 10^5`
- `0 <= nums[i] <= 10^4`

## Hints

> [!tip]- Hint 1
> For the last element you either take it (then skip the previous one) or leave it. That's a recursion with overlapping subproblems.

> [!tip]- Hint 2
> `best(i) = max(nums[i] + best(i - 2), best(i - 1))`. Only the last two values are ever needed, so keep two variables.

## Brute Force

> [!note]- Pseudo Code
> ```
> f(i):                        // best sum using nums[0..i]
>     if i < 0: return 0
>     return max(nums[i] + f(i - 2), f(i - 1))
> return f(n - 1)
> ```

> [!info] Complexity
> **Time:** `O(2^n)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int f(int i, vector<int>& nums) {
>         if (i < 0) return 0;
>         return max(nums[i] + f(i - 2, nums), f(i - 1, nums));  // take it or leave it
>     }
> public:
>     int maximumNonAdjacentSum(vector<int>& nums) { return f((int)nums.size() - 1, nums); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> prev2 = 0, prev1 = 0          // best(i-2), best(i-1)
> for x in nums:
>     cur = max(x + prev2, prev1)
>     prev2 = prev1, prev1 = cur
> return prev1
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maximumNonAdjacentSum(vector<int>& nums) {
>         int prev2 = 0, prev1 = 0;
>         for (int x : nums) {
>             int cur = max(x + prev2, prev1);
>             prev2 = prev1;
>             prev1 = cur;
>         }
>         return prev1;
>     }
> };
> ```

---
[[113-bottom-view-of-bt|← Prev]] · [[00-index|All Problems]] · [[115-maximum-xor-with-an-element-from-an-array|Next →]]

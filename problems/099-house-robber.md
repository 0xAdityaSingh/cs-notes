---
number: 99
title: "House Robber"
difficulty: Core
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# House Robber

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> Houses along a street hold `nums[i]` money each. You can't rob **two adjacent houses** (the alarm would go off). Return the **maximum** amount you can rob.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 2, 3, 1]`
> **Output:** `4`
> **Explanation:** Rob houses 0 and 2: `1 + 3`.

> [!example] Example 2
> **Input:** `nums = [2, 7, 9, 3, 1]`
> **Output:** `12`
> **Explanation:** Rob houses 0, 2 and 4: `2 + 9 + 1`.

> [!example] Example 3
> **Input:** `nums = [5]`
> **Output:** `5`
> **Explanation:** Only one house.

## Constraints

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 400`

## Hints

> [!tip]- Hint 1
> At house `i` you either rob it (and skip `i - 1`) or skip it. So `best(i) = max(best(i - 1), nums[i] + best(i - 2))`.

> [!tip]- Hint 2
> The plain recursion recomputes the same `best(i)` many times. You only ever need the previous two values, so keep two variables.

## Brute Force

> [!note]- Pseudo Code
> ```
> rob(i):                 // best from houses 0..i
>     if i < 0: return 0
>     return max(rob(i - 1), nums[i] + rob(i - 2))
> return rob(n - 1)
> ```

> [!info] Complexity
> **Time:** `O(2^n)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int best(const vector<int>& nums, int i) {
>         if (i < 0) return 0;
>         return max(best(nums, i - 1), nums[i] + best(nums, i - 2));  // skip it, or rob it
>     }
> public:
>     int rob(vector<int>& nums) { return best(nums, (int)nums.size() - 1); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> prev2 = 0, prev1 = 0          // best up to i-2, best up to i-1
> for x in nums:
>     cur = max(prev1, prev2 + x)
>     prev2 = prev1
>     prev1 = cur
> return prev1
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int rob(vector<int>& nums) {
>         int prev2 = 0, prev1 = 0;
>         for (int x : nums) {
>             int cur = max(prev1, prev2 + x);
>             prev2 = prev1;
>             prev1 = cur;
>         }
>         return prev1;
>     }
> };
> ```

---
[[098-top-k-frequent-elements|← Prev]] · [[00-index|All Problems]] · [[100-number-of-connected-components-in-an-undirected-graph|Next →]]

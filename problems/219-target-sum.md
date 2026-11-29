---
number: 219
title: "Target Sum"
difficulty: Core
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Target Sum

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> Given an array `nums` and an integer `target`, put a `+` or `-` sign in front of **every** number and add them up. Return the number of different sign assignments whose total equals `target`.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 1, 1, 1, 1]`, `target = 3`
> **Output:** `5`
> **Explanation:** Choose which one of the five 1s gets the minus sign.

> [!example] Example 2
> **Input:** `nums = [1]`, `target = 1`
> **Output:** `1`

> [!example] Example 3
> **Input:** `nums = [0, 0]`, `target = 0`
> **Output:** `4`
> **Explanation:** Each 0 can be `+0` or `-0`, and every combination sums to 0.

## Constraints

- `1 <= nums.length <= 20`
- `0 <= nums[i] <= 1000`
- `0 <= sum(nums) <= 1000`
- `-1000 <= target <= 1000`

## Hints

> [!tip]- Hint 1
> Trying both signs for every number is a binary recursion with `2^n` leaves.

> [!tip]- Hint 2
> If `P` is the sum of the plus group and `S` the total, then `P - (S - P) = target`, so `P = (S + target) / 2`. Count subsets with that sum using a 1D DP (going from high sums to low).

## Brute Force

> [!note]- Pseudo Code
> ```
> ways(i, sum):
>     if i == n: return 1 if sum == target else 0
>     return ways(i + 1, sum + nums[i]) + ways(i + 1, sum - nums[i])
> return ways(0, 0)
> ```

> [!info] Complexity
> **Time:** `O(2^n)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int ways(vector<int>& nums, int i, int sum, int target) {
>         if (i == (int)nums.size()) return sum == target;
>         return ways(nums, i + 1, sum + nums[i], target) + ways(nums, i + 1, sum - nums[i], target);  // + or -
>     }
> public:
>     int findTargetSumWays(vector<int>& nums, int target) { return ways(nums, 0, 0, target); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> S = sum(nums)
> if |target| > S or (S + target) is odd: return 0
> goal = (S + target) / 2
> dp = array of size goal + 1, dp[0] = 1        // dp[s] = subsets with sum s
> for x in nums:
>     for s from goal down to x: dp[s] += dp[s - x]
> return dp[goal]
> ```

> [!info] Complexity
> **Time:** `O(n · S)` · **Space:** `O(S)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int findTargetSumWays(vector<int>& nums, int target) {
>         int total = accumulate(nums.begin(), nums.end(), 0);
>         if (abs(target) > total || (total + target) % 2) return 0;
>         int goal = (total + target) / 2;  // sum of the numbers that get '+'
>         vector<int> dp(goal + 1, 0);
>         dp[0] = 1;
>         for (int x : nums)
>             for (int s = goal; s >= x; s--) dp[s] += dp[s - x];  // high to low: each number used once
>         return dp[goal];
>     }
> };
> ```

---
[[218-count-and-say|← Prev]] · [[00-index|All Problems]] · [[220-find-the-starting-point-in-ll|Next →]]

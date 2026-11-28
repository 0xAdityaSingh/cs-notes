---
number: 7
title: "Climbing Stairs"
difficulty: Core
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Climbing Stairs

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> You're climbing a staircase with `n` steps. Each move you climb **1 or 2** steps. Return the number of distinct ways to reach the top.

## Examples

> [!example] Example 1
> **Input:** `n = 2`
> **Output:** `2`
> **Explanation:** `1+1` or `2`.

> [!example] Example 2
> **Input:** `n = 3`
> **Output:** `3`
> **Explanation:** `1+1+1`, `1+2`, `2+1`.

> [!example] Example 3
> **Input:** `n = 5`
> **Output:** `8`
> **Explanation:** Ways follow the Fibonacci pattern: 1, 2, 3, 5, 8.

## Constraints

- `1 <= n <= 45`

## Hints

> [!tip]- Hint 1
> To land on step `n`, your last move came from step `n-1` or step `n-2`.

> [!tip]- Hint 2
> So `ways(n) = ways(n-1) + ways(n-2)`. The plain recursion repeats work; you only ever need the **last two** values.

## Brute Force

> [!note]- Pseudo Code
> ```
> ways(n):
>     if n <= 1: return 1
>     return ways(n - 1) + ways(n - 2)
> ```

> [!info] Complexity
> **Time:** `O(2^n)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int climbStairs(int n) {
>         if (n <= 1) return 1;
>         return climbStairs(n - 1) + climbStairs(n - 2);  // last move was 1 or 2 steps
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> prev2 = 1   // ways(0)
> prev1 = 1   // ways(1)
> for i from 2 to n:
>     curr = prev1 + prev2
>     prev2 = prev1
>     prev1 = curr
> return prev1
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int climbStairs(int n) {
>         int prev2 = 1, prev1 = 1;  // ways(i-2), ways(i-1)
>         for (int i = 2; i <= n; i++) {
>             int curr = prev1 + prev2;
>             prev2 = prev1;
>             prev1 = curr;
>         }
>         return prev1;
>     }
> };
> ```

---
[[006-subsets-i|← Prev]] · [[00-index|All Problems]] · [[008-trapping-rainwater|Next →]]

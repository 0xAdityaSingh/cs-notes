---
number: 186
title: "0 and 1 Knapsack"
difficulty: Core
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# 0 and 1 Knapsack

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> You have `n` items; item `i` has weight `wt[i]` and value `val[i]`. A knapsack holds at most total weight `W`. Each item can be taken **at most once** (whole, not fractional).
> - Return the **maximum total value** you can carry.

## Examples

> [!example] Example 1
> **Input:** `wt = [1, 2, 4, 5]`, `val = [5, 4, 8, 6]`, `W = 5`
> **Output:** `13`
> **Explanation:** Take the items of weight 1 and 4: value `5 + 8`.

> [!example] Example 2
> **Input:** `wt = [4, 5, 1]`, `val = [1, 2, 3]`, `W = 4`
> **Output:** `3`
> **Explanation:** Weight 4 + weight 1 exceeds 4, so the best single item is the one worth 3.

> [!example] Example 3
> **Input:** `wt = [3]`, `val = [10]`, `W = 0`
> **Output:** `0`
> **Explanation:** Nothing fits in an empty knapsack.

## Constraints

- `1 <= n <= 1000`
- `0 <= W <= 1000`
- `1 <= wt[i], val[i] <= 1000`

## Hints

> [!tip]- Hint 1
> For the last item you have two choices: skip it, or take it (if it fits) and solve the rest with less capacity.

> [!tip]- Hint 2
> `dp[c]` = best value with capacity `c` using items seen so far. Process each item and loop `c` from `W` **down** to `wt[i]` so the item is used at most once.

## Brute Force

> [!note]- Pseudo Code
> ```
> best(i, cap):              // items 0..i, capacity cap
>     if i < 0: return 0
>     skip = best(i - 1, cap)
>     if wt[i] > cap: return skip
>     take = val[i] + best(i - 1, cap - wt[i])
>     return max(skip, take)
> return best(n - 1, W)
> ```

> [!info] Complexity
> **Time:** `O(2^n)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int best(int i, int cap, vector<int>& wt, vector<int>& val) {
>         if (i < 0) return 0;
>         int skip = best(i - 1, cap, wt, val);
>         if (wt[i] > cap) return skip;
>         return max(skip, val[i] + best(i - 1, cap - wt[i], wt, val));  // take or skip
>     }
> public:
>     int knapsack(vector<int>& wt, vector<int>& val, int W) {
>         return best((int)wt.size() - 1, W, wt, val);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dp = array of W+1 zeros
> for each item i:
>     for c from W down to wt[i]:
>         dp[c] = max(dp[c], val[i] + dp[c - wt[i]])
> return dp[W]
> ```

> [!info] Complexity
> **Time:** `O(n·W)` · **Space:** `O(W)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int knapsack(vector<int>& wt, vector<int>& val, int W) {
>         vector<int> dp(W + 1, 0);  // dp[c] = best value with capacity c
>         for (int i = 0; i < (int)wt.size(); i++)
>             for (int c = W; c >= wt[i]; c--)  // downward: each item used once
>                 dp[c] = max(dp[c], val[i] + dp[c - wt[i]]);
>         return dp[W];
>     }
> };
> ```

---
[[185-find-nth-root-of-a-number|← Prev]] · [[00-index|All Problems]] · [[187-minimum-coins|Next →]]

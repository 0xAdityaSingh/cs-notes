---
number: 187
title: "Minimum Coins"
difficulty: Core
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Minimum Coins

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> Given coin denominations `coins` (unlimited supply of each) and a target `amount`, return the **fewest coins** that add up to `amount`.
> - If the amount can't be made, return `-1`.

## Examples

> [!example] Example 1
> **Input:** `coins = [1, 2, 5]`, `amount = 11`
> **Output:** `3`
> **Explanation:** `5 + 5 + 1`.

> [!example] Example 2
> **Input:** `coins = [2]`, `amount = 3`
> **Output:** `-1`
> **Explanation:** Only even totals can be made.

> [!example] Example 3
> **Input:** `coins = [1]`, `amount = 0`
> **Output:** `0`
> **Explanation:** Zero coins make zero.

## Constraints

- `1 <= coins.length <= 12`
- `1 <= coins[i] <= 2^31 - 1`
- `0 <= amount <= 10^4`

## Hints

> [!tip]- Hint 1
> Greedy (largest coin first) fails, e.g. coins `[1, 3, 4]` and amount 6. Try every coin as the last one used.

> [!tip]- Hint 2
> `dp[a] = 1 + min(dp[a - c])` over coins `c ≤ a`. Fill `dp` from 0 up to `amount`; unreachable amounts stay at infinity.

## Brute Force

> [!note]- Pseudo Code
> ```
> minCoins(a):
>     if a == 0: return 0
>     best = infinity
>     for c in coins:
>         if c <= a:
>             sub = minCoins(a - c)
>             if sub != infinity: best = min(best, sub + 1)
>     return best
> answer = minCoins(amount), or -1 if infinity
> ```

> [!info] Complexity
> **Time:** `O(n^amount) in the worst case` · **Space:** `O(amount) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     const int INF = INT_MAX;
>     int minCoins(vector<int>& coins, int a) {
>         if (a == 0) return 0;
>         int best = INF;
>         for (int c : coins)
>             if (c <= a) {
>                 int sub = minCoins(coins, a - c);  // recomputes the same amounts again and again
>                 if (sub != INF) best = min(best, sub + 1);
>             }
>         return best;
>     }
> public:
>     int coinChange(vector<int>& coins, int amount) {
>         int r = minCoins(coins, amount);
>         return r == INF ? -1 : r;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dp = array of amount+1 values, all infinity; dp[0] = 0
> for a from 1 to amount:
>     for c in coins:
>         if c <= a and dp[a - c] != infinity:
>             dp[a] = min(dp[a], dp[a - c] + 1)
> return dp[amount] == infinity ? -1 : dp[amount]
> ```

> [!info] Complexity
> **Time:** `O(n · amount)` · **Space:** `O(amount)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int coinChange(vector<int>& coins, int amount) {
>         const int INF = INT_MAX;
>         vector<int> dp(amount + 1, INF);  // dp[a] = fewest coins for amount a
>         dp[0] = 0;
>         for (int a = 1; a <= amount; a++)
>             for (int c : coins)
>                 if (c <= a && dp[a - c] != INF) dp[a] = min(dp[a], dp[a - c] + 1);
>         return dp[amount] == INF ? -1 : dp[amount];
>     }
> };
> ```

---
[[186-0-and-1-knapsack|← Prev]] · [[00-index|All Problems]] · [[188-maximum-sum-increasing-subsequence|Next →]]

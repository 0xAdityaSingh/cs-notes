---
number: 162
title: "Best Time to Buy and Sell Stock IV"
difficulty: Pro
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Best Time to Buy and Sell Stock IV

<span class="badge pro">Pro</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> Given an integer `k` and `prices[i]`, the stock price on day `i`, return the maximum profit with **at most `k` transactions**.
> - Each transaction is a buy then a sell; you must sell before buying again.

## Examples

> [!example] Example 1
> **Input:** `k = 2`, `prices = [2, 4, 1]`
> **Output:** `2`
> **Explanation:** Buy at 2, sell at 4.

> [!example] Example 2
> **Input:** `k = 2`, `prices = [3, 2, 6, 5, 0, 3]`
> **Output:** `7`
> **Explanation:** Buy 2 sell 6 (+4), buy 0 sell 3 (+3).

> [!example] Example 3
> **Input:** `k = 1`, `prices = [5]`
> **Output:** `0`
> **Explanation:** One day: no trade possible.

## Constraints

- `1 <= k <= 100`
- `1 <= prices.length <= 1000`
- `0 <= prices[i] <= 1000`

## Hints

> [!tip]- Hint 1
> On each day you either act or skip. The state is (day, holding a share?, transactions left). Plain recursion over it explodes.

> [!tip]- Hint 2
> Keep `buy[j]` and `sell[j]` = best balance after the j-th buy / j-th sell. For each price update j = 1..k: `buy[j] = max(buy[j], sell[j-1] - p)`, `sell[j] = max(sell[j], buy[j] + p)`.

## Brute Force

> [!note]- Pseudo Code
> ```
> f(i, holding, left):
>     if i == n or left == 0: return 0
>     skip = f(i + 1, holding, left)
>     if holding: act = prices[i] + f(i + 1, false, left - 1)   // sell
>     else:       act = -prices[i] + f(i + 1, true, left)       // buy
>     return max(skip, act)
> return f(0, false, k)
> ```

> [!info] Complexity
> **Time:** `O(2^n)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int f(const vector<int>& p, int i, bool holding, int left) {
>         if (i == (int)p.size() || left == 0) return 0;
>         int skip = f(p, i + 1, holding, left);
>         int act = holding ? p[i] + f(p, i + 1, false, left - 1)   // sell closes a transaction
>                           : -p[i] + f(p, i + 1, true, left);       // buy
>         return max(skip, act);
>     }
> public:
>     int maxProfit(int k, vector<int>& prices) { return f(prices, 0, false, k); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> buy[1..k] = -infinity, sell[0..k] = 0
> for p in prices:
>     for j from 1 to k:
>         buy[j]  = max(buy[j], sell[j-1] - p)
>         sell[j] = max(sell[j], buy[j] + p)
> return sell[k]
> ```

> [!info] Complexity
> **Time:** `O(n·k)` · **Space:** `O(k)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maxProfit(int k, vector<int>& prices) {
>         vector<int> buy(k + 1, INT_MIN), sell(k + 1, 0);
>         for (int p : prices)
>             for (int j = 1; j <= k; j++) {
>                 buy[j] = max(buy[j], sell[j - 1] - p);  // j-th buy uses profit of j-1 sales
>                 sell[j] = max(sell[j], buy[j] + p);
>             }
>         return sell[k];
>     }
> };
> ```

---
[[161-pascals-triangle-i|← Prev]] · [[00-index|All Problems]] · [[163-count-subarrays-with-given-xor-k|Next →]]

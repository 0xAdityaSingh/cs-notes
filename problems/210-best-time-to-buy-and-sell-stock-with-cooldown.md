---
number: 210
title: "Best Time to Buy and Sell Stock with Cooldown"
difficulty: Core
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Best Time to Buy and Sell Stock with Cooldown

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> Given `prices[i]`, the price of a stock on day `i`, find the **maximum profit**. You may complete as many transactions as you like, but:
> - You can hold **at most one share** at a time.
> - After you **sell**, you can't buy on the **next day** (a one-day cooldown).

## Examples

> [!example] Example 1
> **Input:** `prices = [1, 2, 3, 0, 2]`
> **Output:** `3`
> **Explanation:** Buy, sell, cooldown, buy, sell: `(2 - 1) + (2 - 0) = 3`.

> [!example] Example 2
> **Input:** `prices = [1]`
> **Output:** `0`

> [!example] Example 3
> **Input:** `prices = [6, 1, 6, 4, 3, 0, 2]`
> **Output:** `7`
> **Explanation:** Buy at 1, sell at 6, cooldown, buy at 0, sell at 2.

## Constraints

- `1 <= prices.length <= 5000`
- `0 <= prices[i] <= 1000`

## Hints

> [!tip]- Hint 1
> On each day you're in one of a few states: holding a share, or not holding (and whether you just sold). Write a recursion `f(day, holding)` that tries each allowed action.

> [!tip]- Hint 2
> Keep three running values: `hold` (best profit while holding), `sold` (just sold today) and `rest` (not holding, free to buy). Each day: `hold = max(hold, rest - p)`, `sold = hold + p`, `rest = max(rest, previous sold)`.

## Brute Force

> [!note]- Pseudo Code
> ```
> f(day, holding):
>     if day >= n: return 0
>     skip = f(day + 1, holding)
>     if holding: act = prices[day] + f(day + 2, false)      // sell, then cooldown
>     else:       act = -prices[day] + f(day + 1, true)      // buy
>     return max(skip, act)
> return f(0, false)
> ```

> [!info] Complexity
> **Time:** `O(2^n)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int f(const vector<int>& p, int day, bool holding) {
>         if (day >= (int)p.size()) return 0;
>         int skip = f(p, day + 1, holding);
>         int act = holding ? p[day] + f(p, day + 2, false)   // sell + cooldown
>                           : -p[day] + f(p, day + 1, true);  // buy
>         return max(skip, act);
>     }
> public:
>     int maxProfit(vector<int>& prices) { return f(prices, 0, false); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> hold = -infinity, sold = 0, rest = 0
> for p in prices:
>     prevSold = sold
>     sold = hold + p               // sell today
>     hold = max(hold, rest - p)    // keep holding, or buy from a rested state
>     rest = max(rest, prevSold)    // cooldown passes
> return max(sold, rest)
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maxProfit(vector<int>& prices) {
>         int hold = INT_MIN / 2, sold = 0, rest = 0;
>         for (int p : prices) {
>             int prevSold = sold;
>             sold = hold + p;              // sell today
>             hold = max(hold, rest - p);   // buy only from a rested day
>             rest = max(rest, prevSold);   // yesterday's sale finishes its cooldown
>         }
>         return max(sold, rest);
>     }
> };
> ```

---
[[209-jump-game-ii|← Prev]] · [[00-index|All Problems]] · [[211-palindrome-number|Next →]]

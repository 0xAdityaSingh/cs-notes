---
number: 264
title: "Best Time to Buy and Sell Stock with Transaction Fee"
difficulty: Core
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Best Time to Buy and Sell Stock with Transaction Fee

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> Given `prices[i]`, the price of a stock on day `i`, and a `fee` charged once per completed transaction (buy + sell), return the **maximum profit**.
> - You may complete as many transactions as you like, but you can hold at most one share at a time.

## Examples

> [!example] Example 1
> **Input:** `prices = [1, 3, 2, 8, 4, 9]`, `fee = 2`
> **Output:** `8`
> **Explanation:** Buy at 1, sell at 8 (profit 7 − 2 = 5); buy at 4, sell at 9 (profit 5 − 2 = 3).

> [!example] Example 2
> **Input:** `prices = [1, 3, 7, 5, 10, 3]`, `fee = 3`
> **Output:** `6`
> **Explanation:** Buy at 1, sell at 10: 9 − 3 = 6.

> [!example] Example 3
> **Input:** `prices = [5]`, `fee = 1`
> **Output:** `0`
> **Explanation:** One day, no trade possible.

## Constraints

- `1 <= prices.length <= 5 * 10^4`
- `1 <= prices[i] < 5 * 10^4`
- `0 <= fee < 5 * 10^4`

## Hints

> [!tip]- Hint 1
> On each day you're in one of two states: holding a share or not. Your choice (buy, sell, wait) depends only on that state.

> [!tip]- Hint 2
> Track two numbers: best profit while **free** and while **holding**. Update both from yesterday's values; pay the fee when selling.

## Brute Force

> [!note]- Pseudo Code
> ```
> best(i, holding):
>     if i == n: return 0
>     wait = best(i + 1, holding)
>     if holding: act = prices[i] - fee + best(i + 1, false)   // sell
>     else:       act = -prices[i] + best(i + 1, true)         // buy
>     return max(wait, act)
> return best(0, false)
> ```

> [!info] Complexity
> **Time:** `O(2^n)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int best(int i, bool holding, vector<int>& p, int fee) {
>         if (i == (int)p.size()) return 0;
>         int wait = best(i + 1, holding, p, fee);
>         int act = holding ? p[i] - fee + best(i + 1, false, p, fee)   // sell today
>                           : -p[i] + best(i + 1, true, p, fee);        // buy today
>         return max(wait, act);
>     }
> public:
>     int maxProfit(vector<int>& prices, int fee) { return best(0, false, prices, fee); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> free = 0, hold = -prices[0]
> for i from 1 to n-1:
>     newFree = max(free, hold + prices[i] - fee)   // sell today
>     newHold = max(hold, free - prices[i])         // buy today
>     free, hold = newFree, newHold
> return free
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maxProfit(vector<int>& prices, int fee) {
>         long long freeP = 0, hold = -prices[0];
>         for (size_t i = 1; i < prices.size(); i++) {
>             long long nf = max(freeP, hold + prices[i] - fee);
>             long long nh = max(hold, freeP - prices[i]);
>             freeP = nf; hold = nh;
>         }
>         return (int)freeP;
>     }
> };
> ```

---
[[263-count-total-nodes-in-a-complete-bt|← Prev]] · [[00-index|All Problems]] · [[265-count-subarrays-with-given-sum|Next →]]

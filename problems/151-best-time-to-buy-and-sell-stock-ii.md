---
number: 151
title: "Best Time to Buy and Sell Stock II"
difficulty: Core
topics: [Dynamic Programming, Greedy Algorithms]
tags: [dsa, dynamic-programming, greedy-algorithms]
status: todo
---
# Best Time to Buy and Sell Stock II

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span> <span class="badge topic">Greedy Algorithms</span>

> [!abstract] Problem
> Given `prices` where `prices[i]` is the stock price on day `i`, return the **maximum profit**. You may complete as many transactions as you like, but you can hold **at most one share** at a time (sell before buying again). Buying and selling on the same day is allowed.

## Examples

> [!example] Example 1
> **Input:** `prices = [7, 1, 5, 3, 6, 4]`
> **Output:** `7`
> **Explanation:** Buy at 1, sell at 5 (+4); buy at 3, sell at 6 (+3).

> [!example] Example 2
> **Input:** `prices = [1, 2, 3, 4, 5]`
> **Output:** `4`
> **Explanation:** Buy at 1, sell at 5, or take every daily gain: same total.

> [!example] Example 3
> **Input:** `prices = [7, 6, 4, 3, 1]`
> **Output:** `0`
> **Explanation:** Prices only fall, so don't trade.

## Constraints

- `1 <= prices.length <= 3 * 10^4`
- `0 <= prices[i] <= 10^4`

## Hints

> [!tip]- Hint 1
> On each day you either hold a share or you don't, and you choose to trade or wait. Exploring every choice is exponential.

> [!tip]- Hint 2
> Any rising stretch's total gain equals the sum of its day-to-day rises. So just add every positive `prices[i] - prices[i-1]`.

## Brute Force

> [!note]- Pseudo Code
> ```
> best(i, holding):
>     if i == n: return 0
>     wait = best(i+1, holding)
>     if holding: trade = prices[i] + best(i+1, false)    // sell
>     else:       trade = -prices[i] + best(i+1, true)    // buy
>     return max(wait, trade)
> return best(0, false)
> ```

> [!info] Complexity
> **Time:** `O(2^n)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int best(const vector<int>& p, int i, bool holding) {
>         if (i == (int)p.size()) return 0;
>         int wait = best(p, i + 1, holding);
>         int trade = holding ? p[i] + best(p, i + 1, false)    // sell today
>                             : -p[i] + best(p, i + 1, true);   // buy today
>         return max(wait, trade);
>     }
> public:
>     int maxProfit(vector<int>& prices) { return best(prices, 0, false); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> profit = 0
> for i from 1 to n-1:
>     if prices[i] > prices[i-1]: profit += prices[i] - prices[i-1]
> return profit
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maxProfit(vector<int>& prices) {
>         int profit = 0;
>         for (size_t i = 1; i < prices.size(); i++)
>             profit += max(0, prices[i] - prices[i - 1]);  // collect every rise
>         return profit;
>     }
> };
> ```

---
[[150-minimum-number-of-platforms-required-for-a-railway|← Prev]] · [[00-index|All Problems]] · [[152-reverse-pairs|Next →]]

---
number: 50
title: "Best Time to Buy and Sell Stock"
difficulty: Core
topics: [Dynamic Programming, Arrays]
tags: [dsa, dynamic-programming, arrays]
status: todo
---
# Best Time to Buy and Sell Stock

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span> <span class="badge topic">Arrays</span>

> [!abstract] Problem
> Given an array `prices` where `prices[i]` is the stock price on day `i`, choose one day to **buy** and a later day to **sell**. Return the maximum profit, or `0` if no profit is possible.

## Examples

> [!example] Example 1
> **Input:** `prices = [7, 1, 5, 3, 6, 4]`
> **Output:** `5`
> **Explanation:** Buy at `1` (day 1), sell at `6` (day 4).

> [!example] Example 2
> **Input:** `prices = [7, 6, 4, 3, 1]`
> **Output:** `0`
> **Explanation:** Prices only fall.

> [!example] Example 3
> **Input:** `prices = [2, 4, 1]`
> **Output:** `2`
> **Explanation:** Buy at `2`, sell at `4`; the later `1` comes too late.

## Constraints

- `1 <= prices.length <= 10^5`
- `0 <= prices[i] <= 10^4`

## Hints

> [!tip]- Hint 1
> Trying every buy/sell pair is O(n²). If you sell on day `i`, which buy day is best?

> [!tip]- Hint 2
> The best buy day for selling on day `i` is the **cheapest day before it**. Track the minimum price seen so far as you scan.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = 0
> for i from 0 to n-1:
>     for j from i+1 to n-1:
>         best = max(best, prices[j] - prices[i])
> return best
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maxProfit(vector<int>& prices) {
>         int n = prices.size(), best = 0;
>         for (int i = 0; i < n; i++)
>             for (int j = i + 1; j < n; j++)  // buy on i, sell on j
>                 best = max(best, prices[j] - prices[i]);
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> minPrice = infinity, best = 0
> for p in prices:
>     minPrice = min(minPrice, p)
>     best = max(best, p - minPrice)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maxProfit(vector<int>& prices) {
>         int minPrice = INT_MAX, best = 0;
>         for (int p : prices) {
>             minPrice = min(minPrice, p);         // cheapest buy so far
>             best = max(best, p - minPrice);      // sell today
>         }
>         return best;
>     }
> };
> ```

---
[[049-string-to-integer-atoi|← Prev]] · [[00-index|All Problems]] · [[051-lru-cache|Next →]]

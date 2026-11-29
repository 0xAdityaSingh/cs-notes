---
number: 159
title: "Best Time to Buy and Sell Stock III"
difficulty: Pro
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Best Time to Buy and Sell Stock III

<span class="badge pro">Pro</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> Given `prices[i]`, the price of a stock on day `i`, return the maximum profit with **at most two transactions**.
> - A transaction is one buy followed by one sell.
> - You can't hold more than one share: sell before buying again.

## Examples

> [!example] Example 1
> **Input:** `prices = [3, 3, 5, 0, 0, 3, 1, 4]`
> **Output:** `6`
> **Explanation:** Buy at 0, sell at 3 (+3); buy at 1, sell at 4 (+3).

> [!example] Example 2
> **Input:** `prices = [1, 2, 3, 4, 5]`
> **Output:** `4`
> **Explanation:** One transaction is best: buy at 1, sell at 5.

> [!example] Example 3
> **Input:** `prices = [7, 6, 4, 3, 1]`
> **Output:** `0`
> **Explanation:** Prices only fall; make no transaction.

## Constraints

- `1 <= prices.length <= 10^5`
- `0 <= prices[i] <= 10^5`

## Hints

> [!tip]- Hint 1
> Two non-overlapping transactions = pick a split day; the best single trade on the left plus the best single trade on the right.

> [!tip]- Hint 2
> Track four running values in one pass: best balance after the 1st buy, 1st sell, 2nd buy, 2nd sell. Each depends only on the previous one.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = 0
> for split from 0 to n-1:
>     left  = best single trade within prices[0 .. split]
>     right = best single trade within prices[split .. n-1]
>     best = max(best, left + right)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int oneTrade(const vector<int>& p, int lo, int hi) {  // best single trade in [lo, hi]
>         int minP = INT_MAX, best = 0;
>         for (int i = lo; i <= hi; i++) {
>             minP = min(minP, p[i]);
>             best = max(best, p[i] - minP);
>         }
>         return best;
>     }
> public:
>     int maxProfit(vector<int>& prices) {
>         int n = prices.size(), best = 0;
>         for (int split = 0; split < n; split++)  // try every split day
>             best = max(best, oneTrade(prices, 0, split) + oneTrade(prices, split, n - 1));
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> buy1 = buy2 = -infinity, sell1 = sell2 = 0
> for p in prices:
>     buy1  = max(buy1, -p)
>     sell1 = max(sell1, buy1 + p)
>     buy2  = max(buy2, sell1 - p)
>     sell2 = max(sell2, buy2 + p)
> return sell2
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maxProfit(vector<int>& prices) {
>         int buy1 = INT_MIN, sell1 = 0, buy2 = INT_MIN, sell2 = 0;
>         for (int p : prices) {
>             buy1 = max(buy1, -p);           // best balance holding the 1st share
>             sell1 = max(sell1, buy1 + p);   // after the 1st sale
>             buy2 = max(buy2, sell1 - p);    // holding the 2nd share
>             sell2 = max(sell2, buy2 + p);   // after the 2nd sale
>         }
>         return sell2;
>     }
> };
> ```

---
[[158-implement-max-heap|← Prev]] · [[00-index|All Problems]] · [[160-job-sequencing-problem|Next →]]

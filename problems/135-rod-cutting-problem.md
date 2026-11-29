---
number: 135
title: "Rod Cutting Problem"
difficulty: Pro
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Rod Cutting Problem

<span class="badge pro">Pro</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> A rod of length `n` can be cut into pieces of integer lengths. `price[i]` is the price of a piece of length `i + 1`. Return the **maximum total price** you can get by cutting the rod (or not cutting it at all) and selling the pieces.

## Examples

> [!example] Example 1
> **Input:** `price = [1, 5, 8, 9, 10, 17, 17, 20]`, `n = 8`
> **Output:** `22`
> **Explanation:** Cut into lengths 2 + 6: 5 + 17 = 22.

> [!example] Example 2
> **Input:** `price = [3, 5, 8, 9, 10, 17, 17, 20]`, `n = 8`
> **Output:** `24`
> **Explanation:** Eight pieces of length 1: 8 × 3 = 24.

> [!example] Example 3
> **Input:** `price = [2]`, `n = 1`
> **Output:** `2`
> **Explanation:** Nothing to cut.

## Constraints

- `1 <= n <= 1000`
- `price.length == n`
- `1 <= price[i] <= 10^5`

## Hints

> [!tip]- Hint 1
> For a rod of length `L`, try every length `k` for the **first** piece: `best(L) = max(price[k-1] + best(L - k))`. Plain recursion repeats the same lengths.

> [!tip]- Hint 2
> Store `best(L)` for every `L` from 1 up to `n`. It's an **unbounded knapsack**: each piece length can be used any number of times.

## Brute Force

> [!note]- Pseudo Code
> ```
> best(L):
>     if L == 0: return 0
>     ans = 0
>     for k from 1 to L:
>         ans = max(ans, price[k-1] + best(L - k))
>     return ans
> ```

> [!info] Complexity
> **Time:** `O(2^n)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int best(vector<int>& price, int L) {
>         if (L == 0) return 0;
>         int ans = 0;
>         for (int k = 1; k <= L; k++)  // first piece has length k
>             ans = max(ans, price[k - 1] + best(price, L - k));
>         return ans;
>     }
> public:
>     int cutRod(vector<int>& price, int n) { return best(price, n); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dp = [0] * (n + 1)
> for L from 1 to n:
>     for k from 1 to L:
>         dp[L] = max(dp[L], price[k-1] + dp[L - k])
> return dp[n]
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int cutRod(vector<int>& price, int n) {
>         vector<int> dp(n + 1, 0);  // dp[L] = best price for a rod of length L
>         for (int L = 1; L <= n; L++)
>             for (int k = 1; k <= L; k++)
>                 dp[L] = max(dp[L], price[k - 1] + dp[L - k]);
>         return dp[n];
>     }
> };
> ```

---
[[134-clone-a-ll-with-random-and-next-pointer|← Prev]] · [[00-index|All Problems]] · [[136-palindrome-partitioning|Next →]]

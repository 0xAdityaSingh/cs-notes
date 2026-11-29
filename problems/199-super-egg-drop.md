---
number: 199
title: "Super Egg Drop"
difficulty: Pro
topics: [Dynamic Programming, Binary Search]
tags: [dsa, dynamic-programming, binary-search]
status: todo
---
# Super Egg Drop

<span class="badge pro">Pro</span> <span class="badge topic">Dynamic Programming</span> <span class="badge topic">Binary Search</span>

> [!abstract] Problem
> You have `k` identical eggs and a building with floors `1` to `n`. There is a floor `f` (`0 <= f <= n`) such that an egg dropped from any floor **above** `f` breaks, and from `f` or below it survives. A broken egg can't be reused; an unbroken one can.
> - Return the **minimum number of moves** that guarantees you find `f`, whatever it is.

## Examples

> [!example] Example 1
> **Input:** `k = 1`, `n = 2`
> **Output:** `2`
> **Explanation:** With one egg you must test floor 1, then floor 2.

> [!example] Example 2
> **Input:** `k = 2`, `n = 6`
> **Output:** `3`

> [!example] Example 3
> **Input:** `k = 3`, `n = 14`
> **Output:** `4`

## Constraints

- `1 <= k <= 100`
- `1 <= n <= 10^4`

## Hints

> [!tip]- Hint 1
> Drop from floor `x`: if it breaks, solve `x - 1` floors with `k - 1` eggs; if not, solve `n - x` floors with `k` eggs. Take the worse case, minimised over `x`.

> [!tip]- Hint 2
> Flip the question: with `m` moves and `k` eggs, how many floors can you cover? `floors(m, k) = floors(m-1, k-1) + floors(m-1, k) + 1`. Find the smallest `m` with `floors(m, k) >= n`.

## Brute Force

> [!note]- Pseudo Code
> ```
> moves(k, n):                    // memoised
>     if n <= 1 or k == 1: return n
>     best = infinity
>     for x from 1 to n:
>         best = min(best, 1 + max(moves(k-1, x-1), moves(k, n-x)))
>     return best
> ```

> [!info] Complexity
> **Time:** `O(k · n²)` · **Space:** `O(k · n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     vector<vector<int>> memo;
>     int moves(int k, int n) {
>         if (n <= 1 || k == 1) return n;
>         int& r = memo[k][n];
>         if (r != -1) return r;
>         r = INT_MAX;
>         for (int x = 1; x <= n; x++)  // try every first floor
>             r = min(r, 1 + max(moves(k - 1, x - 1), moves(k, n - x)));
>         return r;
>     }
> public:
>     int superEggDrop(int k, int n) {
>         memo.assign(k + 1, vector<int>(n + 1, -1));
>         return moves(k, n);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dp[e] = floors coverable with e eggs and m moves (start m = 0, all zero)
> m = 0
> while dp[k] < n:
>     m += 1
>     for e from k down to 1:
>         dp[e] = dp[e - 1] + dp[e] + 1
> return m
> ```

> [!info] Complexity
> **Time:** `O(k · log n)` · **Space:** `O(k)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int superEggDrop(int k, int n) {
>         vector<long long> dp(k + 1, 0);  // dp[e] = floors covered with e eggs in m moves
>         int m = 0;
>         while (dp[k] < n) {
>             m++;
>             for (int e = k; e >= 1; e--)
>                 dp[e] = dp[e - 1] + dp[e] + 1;  // breaks: floors below; survives: floors above; +1 this floor
>         }
>         return m;
>     }
> };
> ```

---
[[198-check-if-ll-is-palindrome-or-not|← Prev]] · [[00-index|All Problems]] · [[200-permutation-sequence|Next →]]

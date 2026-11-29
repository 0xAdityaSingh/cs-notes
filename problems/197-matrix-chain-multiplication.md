---
number: 197
title: "Matrix Chain Multiplication"
difficulty: Pro
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Matrix Chain Multiplication

<span class="badge pro">Pro</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> You're given an array `arr` of length `n` describing `n - 1` matrices: matrix `i` has dimensions `arr[i - 1] × arr[i]`.
> - Multiplying a `p × q` matrix by a `q × r` matrix costs `p · q · r` scalar multiplications.
> - Return the **minimum cost** to multiply the whole chain (you choose where to put the brackets).

## Examples

> [!example] Example 1
> **Input:** `arr = [10, 20, 30, 40, 50]`
> **Output:** `38000`
> **Explanation:** `((AB)C)D`: `6000 + 12000 + 20000`.

> [!example] Example 2
> **Input:** `arr = [10, 15, 20, 25]`
> **Output:** `8000`
> **Explanation:** `(AB)C`: `10·15·20 + 10·20·25`.

> [!example] Example 3
> **Input:** `arr = [1, 2]`
> **Output:** `0`
> **Explanation:** A single matrix needs no multiplication.

## Constraints

- `2 <= arr.length <= 100`
- `1 <= arr[i] <= 500`

## Hints

> [!tip]- Hint 1
> The last multiplication splits the chain `i..j` at some `k` into `i..k` and `k+1..j`. Try every `k`.

> [!tip]- Hint 2
> Memoise `cost(i, j)` or fill a table by chain length: `dp[i][j] = min over k of dp[i][k] + dp[k+1][j] + arr[i-1]·arr[k]·arr[j]`.

## Brute Force

> [!note]- Pseudo Code
> ```
> cost(i, j):                // matrices i..j (1-indexed)
>     if i == j: return 0
>     best = infinity
>     for k from i to j-1:
>         best = min(best, cost(i, k) + cost(k+1, j) + arr[i-1]·arr[k]·arr[j])
>     return best
> return cost(1, n-1)
> ```

> [!info] Complexity
> **Time:** `Exponential` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int cost(vector<int>& a, int i, int j) {
>         if (i == j) return 0;
>         int best = INT_MAX;
>         for (int k = i; k < j; k++)  // last multiplication splits at k
>             best = min(best, cost(a, i, k) + cost(a, k + 1, j) + a[i - 1] * a[k] * a[j]);
>         return best;
>     }
> public:
>     int matrixMultiplication(vector<int>& arr) { return cost(arr, 1, (int)arr.size() - 1); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dp[i][i] = 0
> for len from 2 to n-1:
>     for i from 1 to n-len:
>         j = i + len - 1
>         dp[i][j] = min over k in [i, j-1] of dp[i][k] + dp[k+1][j] + arr[i-1]·arr[k]·arr[j]
> return dp[1][n-1]
> ```

> [!info] Complexity
> **Time:** `O(n³)` · **Space:** `O(n²)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int matrixMultiplication(vector<int>& arr) {
>         int n = arr.size();
>         vector<vector<int>> dp(n, vector<int>(n, 0));  // dp[i][j]: matrices i..j
>         for (int len = 2; len < n; len++)
>             for (int i = 1; i + len - 1 < n; i++) {
>                 int j = i + len - 1;
>                 dp[i][j] = INT_MAX;
>                 for (int k = i; k < j; k++)
>                     dp[i][j] = min(dp[i][j], dp[i][k] + dp[k + 1][j] + arr[i - 1] * arr[k] * arr[j]);
>             }
>         return dp[1][n - 1];
>     }
> };
> ```

---
[[196-remove-duplicates-from-sorted-array|← Prev]] · [[00-index|All Problems]] · [[198-check-if-ll-is-palindrome-or-not|Next →]]

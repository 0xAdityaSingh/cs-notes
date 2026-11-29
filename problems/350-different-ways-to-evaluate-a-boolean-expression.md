---
number: 350
title: "Different Ways to Evaluate a Boolean Expression"
difficulty: Pro
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Different Ways to Evaluate a Boolean Expression

<span class="badge pro">Pro</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> You're given a boolean expression as a string of operands `T` (true) and `F` (false) separated by operators `&` (AND), `|` (OR) and `^` (XOR), for example `"T|T&F^T"`.
>
> Count the number of ways to **fully parenthesize** the expression so that it evaluates to **true**. Return the count modulo `10^9 + 7`.

## Examples

> [!example] Example 1
> **Input:** `exp = "T|T&F^T"`
> **Output:** `4`
> **Explanation:** `((T|T)&(F^T))`, `(T|(T&(F^T)))`, `(((T|T)&F)^T)`, `(T|((T&F)^T))`.

> [!example] Example 2
> **Input:** `exp = "T^F|F"`
> **Output:** `2`
> **Explanation:** `((T^F)|F)` and `(T^(F|F))`.

> [!example] Example 3
> **Input:** `exp = "T"`
> **Output:** `1`
> **Explanation:** A single `T` is already true.

## Constraints

- `1 <= exp.length <= 200`
- The length is odd: operands at even indices, operators at odd indices.

## Hints

> [!tip]- Hint 1
> Pick the operator that is applied **last**; it splits the expression into a left part and a right part. To know how that operator ends up, you need both the number of ways each part is **true** and the number of ways it is **false**.

> [!tip]- Hint 2
> Let `T[i][j]` and `F[i][j]` count the true/false parenthesizations of the operands from `i` to `j`. Combine them per operator, e.g. for `&`: true = `Tl·Tr`; for `|`: true = `total - Fl·Fr`; for `^`: true = `Tl·Fr + Fl·Tr`.

## Brute Force

> [!note]- Pseudo Code
> ```
> ways(i, j) -> (trueWays, falseWays) for exp[i..j]:
>     if i == j: return (1, 0) if exp[i] == 'T' else (0, 1)
>     for each operator k between i and j:
>         (lt, lf) = ways(i, k-1), (rt, rf) = ways(k+1, j)
>         combine according to exp[k] and add to the totals
> return ways(0, n-1).trueWays
> ```

> [!info] Complexity
> **Time:** `Exponential (Catalan number of splits)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     const long long MOD = 1e9 + 7;
>     pair<long long, long long> ways(const string& e, int i, int j) {
>         if (i == j) return e[i] == 'T' ? make_pair(1LL, 0LL) : make_pair(0LL, 1LL);
>         long long t = 0, f = 0;
>         for (int k = i + 1; k < j; k += 2) {  // recomputes the same sub-expressions again and again
>             auto [lt, lf] = ways(e, i, k - 1);
>             auto [rt, rf] = ways(e, k + 1, j);
>             long long all = (lt + lf) % MOD * ((rt + rf) % MOD) % MOD, tw;
>             if (e[k] == '&') tw = lt * rt % MOD;
>             else if (e[k] == '|') tw = (all - lf * rf % MOD + MOD) % MOD;
>             else tw = (lt * rf + lf * rt) % MOD;
>             t = (t + tw) % MOD;
>             f = (f + all - tw + MOD) % MOD;
>         }
>         return {t, f};
>     }
> public:
>     int evaluateExp(string exp) { return ways(exp, 0, exp.size() - 1).first; }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> T, F = n x n tables (only operand indices used)
> T[i][i] = 1 if exp[i] == 'T', F[i][i] = 1 - T[i][i]
> for len from 3 to n step 2:
>     for i (operand), j = i + len - 1:
>         for each operator k in (i, j):
>             combine T/F of [i, k-1] and [k+1, j] by exp[k]
>             add into T[i][j], F[i][j]
> return T[0][n-1]
> ```

> [!info] Complexity
> **Time:** `O(n³)` · **Space:** `O(n²)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int evaluateExp(string exp) {
>         const long long MOD = 1e9 + 7;
>         int n = exp.size();
>         vector<vector<long long>> T(n, vector<long long>(n, 0)), F(n, vector<long long>(n, 0));
>         for (int i = 0; i < n; i += 2) { T[i][i] = exp[i] == 'T'; F[i][i] = exp[i] == 'F'; }
>         for (int len = 3; len <= n; len += 2)
>             for (int i = 0; i + len - 1 < n; i += 2) {
>                 int j = i + len - 1;
>                 for (int k = i + 1; k < j; k += 2) {  // exp[k] is the operator applied last
>                     long long lt = T[i][k - 1], lf = F[i][k - 1], rt = T[k + 1][j], rf = F[k + 1][j];
>                     long long all = (lt + lf) % MOD * ((rt + rf) % MOD) % MOD, tw;
>                     if (exp[k] == '&') tw = lt * rt % MOD;
>                     else if (exp[k] == '|') tw = (all - lf * rf % MOD + MOD) % MOD;
>                     else tw = (lt * rf + lf * rt) % MOD;
>                     T[i][j] = (T[i][j] + tw) % MOD;
>                     F[i][j] = (F[i][j] + all - tw + MOD) % MOD;
>                 }
>             }
>         return T[0][n - 1];
>     }
> };
> ```

---
[[349-palindrome-permutation|← Prev]] · [[00-index|All Problems]]

---
number: 256
title: "Combination Sum III"
difficulty: Pro
topics: [Recursion & Backtracking]
tags: [dsa, recursion-backtracking]
status: todo
---
# Combination Sum III

<span class="badge pro">Pro</span> <span class="badge topic">Recursion & Backtracking</span>

> [!abstract] Problem
> Find all combinations of **`k` distinct numbers** from `1` to `9` that add up to `n`. Each number is used at most once. Return the combinations in any order, with no duplicates.

## Examples

> [!example] Example 1
> **Input:** `k = 3`, `n = 7`
> **Output:** `[[1, 2, 4]]`
> **Explanation:** The only set of three distinct digits summing to 7.

> [!example] Example 2
> **Input:** `k = 3`, `n = 9`
> **Output:** `[[1, 2, 6], [1, 3, 5], [2, 3, 4]]`

> [!example] Example 3
> **Input:** `k = 4`, `n = 1`
> **Output:** `[]`
> **Explanation:** Four distinct positive digits sum to at least 10.

## Constraints

- `2 <= k <= 9`
- `1 <= n <= 60`

## Hints

> [!tip]- Hint 1
> There are only `2^9 = 512` subsets of `{1…9}`. You could check every one for size `k` and sum `n`.

> [!tip]- Hint 2
> Backtrack in increasing order: choose the next number from `start` to 9, and stop early once the running sum exceeds `n` or you already have `k` numbers.

## Brute Force

> [!note]- Pseudo Code
> ```
> result = []
> for mask from 0 to 511:
>     pick = numbers i+1 whose bit i is set in mask
>     if pick.size == k and sum(pick) == n: result.append(pick)
> return result
> ```

> [!info] Complexity
> **Time:** `O(2^9 · 9)` · **Space:** `O(k) per combination`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<int>> combinationSum3(int k, int n) {
>         vector<vector<int>> result;
>         for (int mask = 0; mask < (1 << 9); mask++) {   // every subset of {1..9}
>             vector<int> pick; int sum = 0;
>             for (int i = 0; i < 9; i++)
>                 if (mask >> i & 1) { pick.push_back(i + 1); sum += i + 1; }
>             if ((int)pick.size() == k && sum == n) result.push_back(pick);
>         }
>         return result;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> solve(start, remaining, path):
>     if path.size == k:
>         if remaining == 0: save path
>         return
>     for d from start to 9:
>         if d > remaining: break        // larger digits only overshoot
>         path.push(d); solve(d + 1, remaining - d, path); path.pop()
> solve(1, n, [])
> ```

> [!info] Complexity
> **Time:** `O(C(9, k) · k)` · **Space:** `O(k) recursion`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     void solve(int start, int k, int remaining, vector<int>& path, vector<vector<int>>& out) {
>         if ((int)path.size() == k) { if (remaining == 0) out.push_back(path); return; }
>         for (int d = start; d <= 9 && d <= remaining; d++) {   // prune: digits only grow
>             path.push_back(d);
>             solve(d + 1, k, remaining - d, path, out);
>             path.pop_back();
>         }
>     }
> public:
>     vector<vector<int>> combinationSum3(int k, int n) {
>         vector<vector<int>> out; vector<int> path;
>         solve(1, k, n, path, out);
>         return out;
>     }
> };
> ```

---
[[255-search-insert-position|← Prev]] · [[00-index|All Problems]] · [[257-unique-paths-ii|Next →]]

---
number: 26
title: "Combination Sum"
difficulty: Core
topics: [Recursion & Backtracking]
tags: [dsa, recursion-backtracking]
status: todo
---
# Combination Sum

<span class="badge core">Core</span> <span class="badge topic">Recursion & Backtracking</span>

> [!abstract] Problem
> Given an array of **distinct** integers `candidates` and a `target`, return all unique combinations of candidates that sum to `target`.
> - Each candidate may be used an **unlimited** number of times.
> - Combinations are unique if the count of at least one number differs.

## Examples

> [!example] Example 1
> **Input:** `candidates = [2, 3, 6, 7]`, `target = 7`
> **Output:** `[[2, 2, 3], [7]]`

> [!example] Example 2
> **Input:** `candidates = [2, 3, 5]`, `target = 8`
> **Output:** `[[2, 2, 2, 2], [2, 3, 3], [3, 5]]`

> [!example] Example 3
> **Input:** `candidates = [2]`, `target = 1`
> **Output:** `[]`
> **Explanation:** Nothing sums to 1.

## Constraints

- `1 <= candidates.length <= 30`
- `2 <= candidates[i] <= 40`
- `1 <= target <= 40`

## Hints

> [!tip]- Hint 1
> At each index you either **use** the candidate (and stay on the same index, since it can repeat) or **move on** to the next one.

> [!tip]- Hint 2
> Sort the candidates first. Inside a loop over choices, `break` as soon as a candidate exceeds the remaining target, since every later one is bigger.

## Brute Force

> [!note]- Pseudo Code
> ```
> solve(i, remaining, path):
>     if remaining == 0: save path; return
>     if i == n or remaining < 0: return
>     path.push(candidates[i])
>     solve(i, remaining - candidates[i], path)   // use it again
>     path.pop()
>     solve(i + 1, remaining, path)               // move on
> solve(0, target, [])
> ```

> [!info] Complexity
> **Time:** `O(2^(target/min) · k)` · **Space:** `O(target/min) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     void solve(int i, int remaining, vector<int>& c, vector<int>& path, vector<vector<int>>& result) {
>         if (remaining == 0) { result.push_back(path); return; }
>         if (i == (int)c.size() || remaining < 0) return;
>         path.push_back(c[i]);
>         solve(i, remaining - c[i], c, path, result);  // take c[i], stay on i
>         path.pop_back();
>         solve(i + 1, remaining, c, path, result);     // skip c[i]
>     }
> public:
>     vector<vector<int>> combinationSum(vector<int>& candidates, int target) {
>         vector<vector<int>> result;
>         vector<int> path;
>         solve(0, target, candidates, path, result);
>         return result;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> sort candidates
> solve(start, remaining, path):
>     if remaining == 0: save path; return
>     for i from start to n-1:
>         if candidates[i] > remaining: break     // the rest are bigger too
>         path.push(candidates[i])
>         solve(i, remaining - candidates[i], path)
>         path.pop()
> solve(0, target, [])
> ```

> [!info] Complexity
> **Time:** `O(2^(target/min) · k), with heavy pruning` · **Space:** `O(target/min) recursion`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     void solve(int start, int remaining, vector<int>& c, vector<int>& path, vector<vector<int>>& result) {
>         if (remaining == 0) { result.push_back(path); return; }
>         for (int i = start; i < (int)c.size(); i++) {
>             if (c[i] > remaining) break;  // sorted, so prune the rest
>             path.push_back(c[i]);
>             solve(i, remaining - c[i], c, path, result);
>             path.pop_back();
>         }
>     }
> public:
>     vector<vector<int>> combinationSum(vector<int>& candidates, int target) {
>         sort(candidates.begin(), candidates.end());
>         vector<vector<int>> result;
>         vector<int> path;
>         solve(0, target, candidates, path, result);
>         return result;
>     }
> };
> ```

---
[[025-longest-common-subsequence|← Prev]] · [[00-index|All Problems]] · [[027-median-of-2-sorted-arrays|Next →]]

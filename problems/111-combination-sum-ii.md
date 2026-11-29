---
number: 111
title: "Combination Sum II"
difficulty: Core
topics: [Recursion & Backtracking]
tags: [dsa, recursion-backtracking]
status: todo
---
# Combination Sum II

<span class="badge core">Core</span> <span class="badge topic">Recursion & Backtracking</span>

> [!abstract] Problem
> Given an array `candidates` (which may contain **duplicates**) and an integer `target`, return all **unique** combinations where the chosen numbers sum to `target`.
> - Each number may be used **at most once**.
> - The answer must not contain duplicate combinations. Return each combination in non-decreasing order.

## Examples

> [!example] Example 1
> **Input:** `candidates = [10, 1, 2, 7, 6, 1, 5]`, `target = 8`
> **Output:** `[[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]`
> **Explanation:** The two `1`s can be used together, but `[1, 7]` appears only once.

> [!example] Example 2
> **Input:** `candidates = [2, 5, 2, 1, 2]`, `target = 5`
> **Output:** `[[1, 2, 2], [5]]`

> [!example] Example 3
> **Input:** `candidates = [3]`, `target = 2`
> **Output:** `[]`
> **Explanation:** No combination reaches 2.

## Constraints

- `1 <= candidates.length <= 100`
- `1 <= candidates[i] <= 50`
- `1 <= target <= 30`

## Hints

> [!tip]- Hint 1
> Generating every subset works, but equal numbers produce the same combination many times. How can you make duplicates impossible instead of filtering them?

> [!tip]- Hint 2
> **Sort** first. While backtracking, at each depth skip a candidate equal to the previous one at the **same** depth (`i > start && c[i] == c[i-1]`), and stop once a candidate exceeds the remaining target.

## Brute Force

> [!note]- Pseudo Code
> ```
> results = empty set
> for every subset mask of candidates:
>     if sum of chosen == target:
>         add sorted(chosen) to results
> return results as a list
> ```

> [!info] Complexity
> **Time:** `O(2^n · n log n)` · **Space:** `O(2^n · n) for the set`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<int>> combinationSum2(vector<int>& candidates, int target) {
>         int n = candidates.size();
>         set<vector<int>> found;  // set removes repeated combinations
>         // ponytail: bitmask enumeration, only viable for small n
>         for (long long mask = 0; mask < (1LL << n); mask++) {
>             vector<int> pick; int sum = 0;
>             for (int i = 0; i < n; i++)
>                 if (mask >> i & 1) { pick.push_back(candidates[i]); sum += candidates[i]; }
>             if (sum == target) { sort(pick.begin(), pick.end()); found.insert(pick); }
>         }
>         return vector<vector<int>>(found.begin(), found.end());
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
>         if i > start and c[i] == c[i-1]: continue   // same value at this depth
>         if c[i] > remaining: break
>         path.push(c[i]); solve(i + 1, remaining - c[i], path); path.pop()
> solve(0, target, [])
> ```

> [!info] Complexity
> **Time:** `O(2^n · k)` · **Space:** `O(n) recursion`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     void solve(int start, int remaining, vector<int>& c, vector<int>& path, vector<vector<int>>& out) {
>         if (remaining == 0) { out.push_back(path); return; }
>         for (int i = start; i < (int)c.size(); i++) {
>             if (i > start && c[i] == c[i - 1]) continue;  // skip duplicate choice at this depth
>             if (c[i] > remaining) break;                  // sorted: the rest are bigger
>             path.push_back(c[i]);
>             solve(i + 1, remaining - c[i], c, path, out);
>             path.pop_back();
>         }
>     }
> public:
>     vector<vector<int>> combinationSum2(vector<int>& candidates, int target) {
>         sort(candidates.begin(), candidates.end());
>         vector<vector<int>> out; vector<int> path;
>         solve(0, target, candidates, path, out);
>         return out;
>     }
> };
> ```

---
[[110-segregate-odd-and-even-nodes-in-linked-list|← Prev]] · [[00-index|All Problems]] · [[112-search-in-rotated-sorted-array-ii|Next →]]

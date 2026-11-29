---
number: 175
title: "Maximum Sum Combination"
difficulty: Core
topics: [Heaps, Sorting]
tags: [dsa, heaps, sorting]
status: todo
---
# Maximum Sum Combination

<span class="badge core">Core</span> <span class="badge topic">Heaps</span> <span class="badge topic">Sorting</span>

> [!abstract] Problem
> Given two integer arrays `a` and `b` of the same length `n` and an integer `k`, consider all `n²` sums `a[i] + b[j]`. Return the **k largest** of these sums in non-increasing order.

## Examples

> [!example] Example 1
> **Input:** `a = [3, 2]`, `b = [1, 4]`, `k = 2`
> **Output:** `[7, 6]`
> **Explanation:** Sums: 3+4=7, 2+4=6, 3+1=4, 2+1=3.

> [!example] Example 2
> **Input:** `a = [1, 4, 2, 3]`, `b = [2, 5, 1, 6]`, `k = 4`
> **Output:** `[10, 9, 9, 8]`
> **Explanation:** 4+6, 3+6, 4+5, then 2+6 (or 3+5).

> [!example] Example 3
> **Input:** `a = [5]`, `b = [5]`, `k = 1`
> **Output:** `[10]`

## Constraints

- `1 <= n <= 10^5`
- `1 <= k <= n`
- `1 <= a[i], b[i] <= 10^4`

## Hints

> [!tip]- Hint 1
> Generating all n² sums and sorting works for small n, but n can be 10⁵.

> [!tip]- Hint 2
> Sort both arrays descending. The largest sum is `a[0] + b[0]`; the next candidates of any pair `(i, j)` are `(i+1, j)` and `(i, j+1)`. Use a **max-heap** of candidates and a **visited set** of index pairs, popping k times.

## Brute Force

> [!note]- Pseudo Code
> ```
> sums = every a[i] + b[j]
> sort sums descending
> return first k
> ```

> [!info] Complexity
> **Time:** `O(n² log n)` · **Space:** `O(n²)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> maxCombinations(vector<int> a, vector<int> b, int k) {
>         vector<int> sums;
>         for (int x : a)
>             for (int y : b) sums.push_back(x + y);  // all n^2 pairs
>         sort(sums.rbegin(), sums.rend());
>         return vector<int>(sums.begin(), sums.begin() + k);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> sort a and b descending
> heap = max-heap of (a[0]+b[0], 0, 0); seen = {(0,0)}
> repeat k times:
>     (s, i, j) = heap.pop(); result.append(s)
>     for (ni, nj) in [(i+1, j), (i, j+1)]:
>         if in range and (ni, nj) not in seen:
>             seen.add((ni, nj)); heap.push((a[ni]+b[nj], ni, nj))
> ```

> [!info] Complexity
> **Time:** `O(n log n + k log k)` · **Space:** `O(k)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> maxCombinations(vector<int> a, vector<int> b, int k) {
>         int n = a.size();
>         sort(a.rbegin(), a.rend());
>         sort(b.rbegin(), b.rend());
>         priority_queue<tuple<int, int, int>> heap;  // (sum, i, j)
>         set<pair<int, int>> seen;
>         heap.push({a[0] + b[0], 0, 0});
>         seen.insert({0, 0});
>         vector<int> res;
>         while ((int)res.size() < k) {
>             auto [s, i, j] = heap.top(); heap.pop();
>             res.push_back(s);
>             if (i + 1 < n && seen.insert({i + 1, j}).second) heap.push({a[i + 1] + b[j], i + 1, j});
>             if (j + 1 < n && seen.insert({i, j + 1}).second) heap.push({a[i] + b[j + 1], i, j + 1});
>         }
>         return res;
>     }
> };
> ```

---
[[174-fractional-knapsack|← Prev]] · [[00-index|All Problems]] · [[176-sort-a-stack|Next →]]

---
number: 202
title: "Matrix Median"
difficulty: Pro
topics: [Binary Search]
tags: [dsa, binary-search]
status: todo
---
# Matrix Median

<span class="badge pro">Pro</span> <span class="badge topic">Binary Search</span>

> [!abstract] Problem
> Given an `R x C` matrix where **every row is sorted** in non-decreasing order and `R · C` is **odd**, return the **median** of all its elements.

## Examples

> [!example] Example 1
> **Input:** `matrix = [[1, 3, 5], [2, 6, 9], [3, 6, 9]]`
> **Output:** `5`
> **Explanation:** Sorted: `1, 2, 3, 3, 5, 6, 6, 9, 9`; the middle (5th) value is 5.

> [!example] Example 2
> **Input:** `matrix = [[1], [2], [3]]`
> **Output:** `2`

> [!example] Example 3
> **Input:** `matrix = [[7]]`
> **Output:** `7`
> **Explanation:** A single element is its own median.

## Constraints

- `1 <= R, C <= 500`
- `R · C` is odd
- `1 <= matrix[i][j] <= 10^9`
- Each row is sorted.

## Hints

> [!tip]- Hint 1
> Flattening and sorting works, but ignores that each row is already sorted.

> [!tip]- Hint 2
> **Binary search on the value.** For a candidate `x`, count how many elements are `<= x` using `upper_bound` on each row. The median is the smallest `x` whose count exceeds `R·C / 2`.

## Brute Force

> [!note]- Pseudo Code
> ```
> all = every element of the matrix
> sort all
> return all[size / 2]
> ```

> [!info] Complexity
> **Time:** `O(R·C · log(R·C))` · **Space:** `O(R·C)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int matrixMedian(vector<vector<int>>& matrix) {
>         vector<int> all;
>         for (auto& row : matrix) all.insert(all.end(), row.begin(), row.end());
>         sort(all.begin(), all.end());
>         return all[all.size() / 2];
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> lo = smallest first element, hi = largest last element
> need = (R·C) / 2 + 1          // elements that must be <= median
> while lo < hi:
>     mid = lo + (hi - lo) / 2
>     count = sum over rows of (number of elements <= mid)   // upper_bound
>     if count < need: lo = mid + 1
>     else: hi = mid
> return lo
> ```

> [!info] Complexity
> **Time:** `O(R · log C · log(maxValue))` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int matrixMedian(vector<vector<int>>& matrix) {
>         int lo = INT_MAX, hi = INT_MIN;
>         for (auto& row : matrix) { lo = min(lo, row.front()); hi = max(hi, row.back()); }
>         int need = (int)(matrix.size() * matrix[0].size()) / 2 + 1;
>         while (lo < hi) {
>             int mid = lo + (hi - lo) / 2;
>             int count = 0;  // how many elements are <= mid
>             for (auto& row : matrix) count += upper_bound(row.begin(), row.end(), mid) - row.begin();
>             if (count < need) lo = mid + 1;
>             else hi = mid;
>         }
>         return lo;
>     }
> };
> ```

---
[[201-topological-sort-or-kahns-algorithm|← Prev]] · [[00-index|All Problems]] · [[203-bipartite-graph|Next →]]

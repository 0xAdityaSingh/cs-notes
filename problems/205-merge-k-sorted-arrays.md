---
number: 205
title: "Merge K Sorted Arrays"
difficulty: Pro
topics: [Heaps, Sorting]
tags: [dsa, heaps, sorting]
status: todo
---
# Merge K Sorted Arrays

<span class="badge pro">Pro</span> <span class="badge topic">Heaps</span> <span class="badge topic">Sorting</span>

> [!abstract] Problem
> Given `k` arrays, each sorted in non-decreasing order, merge them into a **single sorted array**.

## Examples

> [!example] Example 1
> **Input:** `arrs = [[1, 4, 7], [2, 5, 8], [3, 6, 9]]`
> **Output:** `[1, 2, 3, 4, 5, 6, 7, 8, 9]`

> [!example] Example 2
> **Input:** `arrs = [[1, 3], [], [2, 2, 10]]`
> **Output:** `[1, 2, 2, 3, 10]`
> **Explanation:** Empty arrays and duplicates are allowed.

> [!example] Example 3
> **Input:** `arrs = [[5]]`
> **Output:** `[5]`

## Constraints

- `1 <= k <= 10^4`
- Total elements `N <= 10^5`
- `-10^9 <= value <= 10^9`

## Hints

> [!tip]- Hint 1
> Concatenating and sorting is `O(N log N)` and ignores that each array is already sorted.

> [!tip]- Hint 2
> The next output element is always the smallest among the `k` current heads. Keep those heads in a **min-heap** of `(value, array, index)`: pop the smallest, then push the next element from the same array.

## Brute Force

> [!note]- Pseudo Code
> ```
> all = concatenate every array
> sort all
> return all
> ```

> [!info] Complexity
> **Time:** `O(N log N)` · **Space:** `O(N)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> mergeKArrays(vector<vector<int>>& arrs) {
>         vector<int> all;
>         for (auto& a : arrs) all.insert(all.end(), a.begin(), a.end());
>         sort(all.begin(), all.end());  // ignores the existing order
>         return all;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> heap = min-heap of (value, array i, index j)
> for each non-empty array i: push (arrs[i][0], i, 0)
> while heap not empty:
>     (v, i, j) = heap.pop()
>     result.append(v)
>     if j + 1 < arrs[i].size: push (arrs[i][j+1], i, j+1)
> return result
> ```

> [!info] Complexity
> **Time:** `O(N log k)` · **Space:** `O(k) heap + output`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> mergeKArrays(vector<vector<int>>& arrs) {
>         using T = tuple<int, int, int>;  // value, array, index
>         priority_queue<T, vector<T>, greater<T>> heap;
>         for (int i = 0; i < (int)arrs.size(); i++)
>             if (!arrs[i].empty()) heap.push({arrs[i][0], i, 0});
>         vector<int> result;
>         while (!heap.empty()) {
>             auto [v, i, j] = heap.top(); heap.pop();
>             result.push_back(v);
>             if (j + 1 < (int)arrs[i].size()) heap.push({arrs[i][j + 1], i, j + 1});  // next from same array
>         }
>         return result;
>     }
> };
> ```

---
[[204-zig-zag-or-spiral-traversal|← Prev]] · [[00-index|All Problems]] · [[206-floor-and-ceil-in-a-bst|Next →]]

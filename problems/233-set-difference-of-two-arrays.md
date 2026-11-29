---
number: 233
title: "Set Difference of Two Arrays"
difficulty: Core
topics: [Hashing]
tags: [dsa, hashing]
status: todo
---
# Set Difference of Two Arrays

<span class="badge core">Core</span> <span class="badge topic">Hashing</span>

> [!abstract] Problem
> Given two integer arrays `a` and `b`, return the **set difference** `a − b`: every distinct value that appears in `a` but not in `b`.
> - Return the values in **increasing order**, each at most once.

## Examples

> [!example] Example 1
> **Input:** `a = [1, 2, 3, 4, 5]`, `b = [2, 4, 6]`
> **Output:** `[1, 3, 5]`
> **Explanation:** 2 and 4 are removed; 6 isn't in `a`, so it doesn't matter.

> [!example] Example 2
> **Input:** `a = [5, 5, 1, 1]`, `b = [1]`
> **Output:** `[5]`
> **Explanation:** Duplicates in `a` appear once in the answer.

> [!example] Example 3
> **Input:** `a = [1, 2]`, `b = [1, 2, 3]`
> **Output:** `[]`
> **Explanation:** Every value of `a` is also in `b`.

## Constraints

- `1 <= a.length, b.length <= 10^5`
- `-10^9 <= a[i], b[i] <= 10^9`

## Hints

> [!tip]- Hint 1
> For each value of `a`, you need to answer: is it in `b`? Scanning `b` every time is slow.

> [!tip]- Hint 2
> Put `b` into a **hash set** for O(1) membership checks. Collect the values of `a` that aren't in it, then sort and remove duplicates.

## Brute Force

> [!note]- Pseudo Code
> ```
> result = []
> for x in a:
>     if x is not in b (linear scan) and x is not in result (linear scan):
>         result.append(x)
> sort result
> return result
> ```

> [!info] Complexity
> **Time:** `O(n·m + n²)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> setDifference(vector<int>& a, vector<int>& b) {
>         vector<int> result;
>         for (int x : a) {
>             if (find(b.begin(), b.end(), x) != b.end()) continue;          // scan b
>             if (find(result.begin(), result.end(), x) != result.end()) continue;  // already taken
>             result.push_back(x);
>         }
>         sort(result.begin(), result.end());
>         return result;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> inB = hash set of b
> result = [x for x in a if x not in inB]
> sort result, remove duplicates
> return result
> ```

> [!info] Complexity
> **Time:** `O(n log n + m)` · **Space:** `O(n + m)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> setDifference(vector<int>& a, vector<int>& b) {
>         unordered_set<int> inB(b.begin(), b.end());
>         vector<int> result;
>         for (int x : a)
>             if (!inB.count(x)) result.push_back(x);
>         sort(result.begin(), result.end());
>         result.erase(unique(result.begin(), result.end()), result.end());
>         return result;
>     }
> };
> ```

---
[[232-surrounded-regions|← Prev]] · [[00-index|All Problems]] · [[234-flatten-binary-tree-to-linked-list|Next →]]

---
number: 178
title: "Longest Subarray with Sum K"
difficulty: Core
topics: [Hashing, Arrays, Prefix Sum]
tags: [dsa, hashing, arrays, prefix-sum]
status: todo
---
# Longest Subarray with Sum K

<span class="badge core">Core</span> <span class="badge topic">Hashing</span> <span class="badge topic">Arrays</span> <span class="badge topic">Prefix Sum</span>

> [!abstract] Problem
> Given an integer array `a` (which may contain **negative** numbers) and an integer `k`, return the length of the **longest contiguous subarray** whose sum equals `k`. Return `0` if there is none.

## Examples

> [!example] Example 1
> **Input:** `a = [10, 5, 2, 7, 1, 9]`, `k = 15`
> **Output:** `4`
> **Explanation:** `[5, 2, 7, 1]` sums to 15.

> [!example] Example 2
> **Input:** `a = [-1, 2, 3]`, `k = 5`
> **Output:** `2`
> **Explanation:** `[2, 3]`.

> [!example] Example 3
> **Input:** `a = [1, 2, 3]`, `k = 10`
> **Output:** `0`
> **Explanation:** No subarray sums to 10.

## Constraints

- `1 <= a.length <= 10^5`
- `-10^4 <= a[i] <= 10^4`
- `-10^9 <= k <= 10^9`

## Hints

> [!tip]- Hint 1
> Checking every subarray is O(n²). With negatives allowed, a sliding window doesn't work because sums aren't monotonic.

> [!tip]- Hint 2
> With prefix sums `P`, a subarray `(j, i]` sums to `k` exactly when `P[i] - P[j] = k`. Store the **first** index where each prefix sum appears in a hash map, and look up `P[i] - k`.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = 0
> for i from 0 to n-1:
>     sum = 0
>     for j from i to n-1:
>         sum += a[j]
>         if sum == k: best = max(best, j - i + 1)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int longestSubarray(vector<int>& a, int k) {
>         int n = a.size(), best = 0;
>         for (int i = 0; i < n; i++) {
>             long long sum = 0;
>             for (int j = i; j < n; j++) {
>                 sum += a[j];
>                 if (sum == k) best = max(best, j - i + 1);
>             }
>         }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> first = map with first[0] = -1
> sum = 0, best = 0
> for i from 0 to n-1:
>     sum += a[i]
>     if (sum - k) in first: best = max(best, i - first[sum - k])
>     if sum not in first: first[sum] = i      // keep the earliest index
> return best
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int longestSubarray(vector<int>& a, int k) {
>         unordered_map<long long, int> first;  // prefix sum -> earliest index
>         first[0] = -1;
>         long long sum = 0;
>         int best = 0;
>         for (int i = 0; i < (int)a.size(); i++) {
>             sum += a[i];
>             auto it = first.find(sum - k);
>             if (it != first.end()) best = max(best, i - it->second);
>             first.emplace(sum, i);  // emplace keeps the earlier index if present
>         }
>         return best;
>     }
> };
> ```

---
[[177-inorder-successor-and-predecessor-in-bst|← Prev]] · [[00-index|All Problems]] · [[179-flood-fill-algorithm|Next →]]

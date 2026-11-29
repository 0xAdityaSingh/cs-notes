---
number: 283
title: "Finding Equilibrium Index in an Array"
difficulty: Basic
topics: [Arrays, Prefix Sum]
tags: [dsa, arrays, prefix-sum]
status: todo
---
# Finding Equilibrium Index in an Array

<span class="badge basic">Basic</span> <span class="badge topic">Arrays</span> <span class="badge topic">Prefix Sum</span>

> [!abstract] Problem
> An **equilibrium index** `i` of an array is one where the sum of elements **before** `i` equals the sum of elements **after** `i` (the element at `i` belongs to neither side). Return the **first** equilibrium index, or `-1` if there isn't one.

## Examples

> [!example] Example 1
> **Input:** `arr = [-7, 1, 5, 2, -4, 3, 0]`
> **Output:** `3`
> **Explanation:** Left of index 3: `-7 + 1 + 5 = -1`. Right: `-4 + 3 + 0 = -1`.

> [!example] Example 2
> **Input:** `arr = [1, 2, 3]`
> **Output:** `-1`
> **Explanation:** No index balances the two sides.

> [!example] Example 3
> **Input:** `arr = [5]`
> **Output:** `0`
> **Explanation:** Both sides are empty, so both sums are 0.

## Constraints

- `1 <= arr.length <= 10^5`
- `-10^4 <= arr[i] <= 10^4`

## Hints

> [!tip]- Hint 1
> For each index you could add up the left part and the right part separately, but that's O(n) work per index.

> [!tip]- Hint 2
> Compute the total once. Walking left to right, keep `left` = sum before i; then `right = total - left - arr[i]`. Check `left == right`, then add `arr[i]` to `left`.

## Brute Force

> [!note]- Pseudo Code
> ```
> for i from 0 to n-1:
>     left = sum of arr[0 .. i-1]
>     right = sum of arr[i+1 .. n-1]
>     if left == right: return i
> return -1
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int equilibriumIndex(vector<int>& arr) {
>         int n = arr.size();
>         for (int i = 0; i < n; i++) {
>             long long left = 0, right = 0;
>             for (int j = 0; j < i; j++) left += arr[j];
>             for (int j = i + 1; j < n; j++) right += arr[j];
>             if (left == right) return i;
>         }
>         return -1;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> total = sum(arr), left = 0
> for i from 0 to n-1:
>     if left == total - left - arr[i]: return i
>     left += arr[i]
> return -1
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int equilibriumIndex(vector<int>& arr) {
>         long long total = 0, left = 0;
>         for (int x : arr) total += x;
>         for (int i = 0; i < (int)arr.size(); i++) {
>             if (left == total - left - arr[i]) return i;  // right sum without looping
>             left += arr[i];
>         }
>         return -1;
>     }
> };
> ```

---
[[282-k-nearest-integers|← Prev]] · [[00-index|All Problems]] · [[284-making-a-large-island|Next →]]

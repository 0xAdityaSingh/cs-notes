---
number: 282
title: "K Nearest Integers"
difficulty: Core
topics: [Heaps, Binary Search, Two Pointers]
tags: [dsa, heaps, binary-search, two-pointers]
status: todo
---
# K Nearest Integers

<span class="badge core">Core</span> <span class="badge topic">Heaps</span> <span class="badge topic">Binary Search</span> <span class="badge topic">Two Pointers</span>

> [!abstract] Problem
> Given a **sorted** integer array `arr`, an integer `k` and a value `x`, return the `k` integers in `arr` closest to `x`, in ascending order.
> - `a` is closer to `x` than `b` if `|a - x| < |b - x|`, or the distances are equal and `a < b`.

## Examples

> [!example] Example 1
> **Input:** `arr = [1, 2, 3, 4, 5]`, `k = 4`, `x = 3`
> **Output:** `[1, 2, 3, 4]`
> **Explanation:** 1 and 5 are equally far from 3; the smaller one wins.

> [!example] Example 2
> **Input:** `arr = [1, 1, 2, 3, 4, 5]`, `k = 4`, `x = -1`
> **Output:** `[1, 1, 2, 3]`
> **Explanation:** `x` is below every element.

> [!example] Example 3
> **Input:** `arr = [1, 3]`, `k = 1`, `x = 2`
> **Output:** `[1]`
> **Explanation:** Tie between 1 and 3.

## Constraints

- `1 <= k <= arr.length <= 10^4`
- `arr` is sorted in ascending order.
- `-10^4 <= arr[i], x <= 10^4`

## Hints

> [!tip]- Hint 1
> Sorting all elements by `(|a - x|, a)` and taking the first k works, or keep a max-heap of size k. Both ignore that `arr` is already sorted.

> [!tip]- Hint 2
> The answer is a **contiguous window** of length k. Binary search its left edge `L` in `[0, n - k]`: if `x - arr[mid] > arr[mid + k] - x`, the window should move right.

## Brute Force

> [!note]- Pseudo Code
> ```
> copy arr and sort it by (|a - x|, a)
> take the first k
> sort those k ascending and return
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> findClosestElements(vector<int>& arr, int k, int x) {
>         vector<int> v = arr;
>         sort(v.begin(), v.end(), [x](int a, int b) {
>             return abs(a - x) != abs(b - x) ? abs(a - x) < abs(b - x) : a < b;
>         });
>         v.resize(k);
>         sort(v.begin(), v.end());
>         return v;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> lo = 0, hi = n - k            // left edge of the window
> while lo < hi:
>     mid = (lo + hi) / 2
>     if x - arr[mid] > arr[mid + k] - x: lo = mid + 1   // arr[mid] is worse than arr[mid+k]
>     else: hi = mid
> return arr[lo .. lo + k - 1]
> ```

> [!info] Complexity
> **Time:** `O(log(n - k) + k)` · **Space:** `O(1) extra`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> findClosestElements(vector<int>& arr, int k, int x) {
>         int lo = 0, hi = (int)arr.size() - k;
>         while (lo < hi) {
>             int mid = lo + (hi - lo) / 2;
>             if (x - arr[mid] > arr[mid + k] - x) lo = mid + 1;  // window should slide right
>             else hi = mid;
>         }
>         return vector<int>(arr.begin() + lo, arr.begin() + lo + k);
>     }
> };
> ```

---
[[281-remove-k-digits|← Prev]] · [[00-index|All Problems]] · [[283-finding-equilibrium-index-in-an-array|Next →]]

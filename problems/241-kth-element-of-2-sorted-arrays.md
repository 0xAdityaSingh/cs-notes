---
number: 241
title: "Kth Element of 2 Sorted Arrays"
difficulty: Pro
topics: [Binary Search]
tags: [dsa, binary-search]
status: todo
---
# Kth Element of 2 Sorted Arrays

<span class="badge pro">Pro</span> <span class="badge topic">Binary Search</span>

> [!abstract] Problem
> Given two arrays `a` and `b`, each sorted in ascending order, and an integer `k`, return the **k-th smallest element** (1-indexed) of the combined array, without fully merging them if you can avoid it.

## Examples

> [!example] Example 1
> **Input:** `a = [2, 3, 6, 7, 9]`, `b = [1, 4, 8, 10]`, `k = 5`
> **Output:** `6`
> **Explanation:** Merged: `1, 2, 3, 4, 6, 7, 8, 9, 10`; the 5th is 6.

> [!example] Example 2
> **Input:** `a = [100, 112, 256, 349, 770]`, `b = [72, 86, 113, 119, 265, 445, 892]`, `k = 7`
> **Output:** `256`

> [!example] Example 3
> **Input:** `a = []`, `b = [5, 6]`, `k = 2`
> **Output:** `6`
> **Explanation:** One array may be empty.

## Constraints

- `0 <= a.length, b.length <= 10^6`
- `1 <= k <= a.length + b.length`
- `0 <= a[i], b[i] < 10^9`

## Hints

> [!tip]- Hint 1
> Merging with two pointers and stopping at the k-th step works in O(k). Can you decide how many elements come from each array directly?

> [!tip]- Hint 2
> Binary search on `cut`, the number of elements taken from the smaller array (the rest, `k − cut`, come from the other). The split is right when `a[cut−1] <= b[k−cut]` and `b[k−cut−1] <= a[cut]`.

## Brute Force

> [!note]- Pseudo Code
> ```
> i = 0, j = 0
> repeat k times:
>     take the smaller of a[i] and b[j] (whichever exists), advance that pointer
> return the last value taken
> ```

> [!info] Complexity
> **Time:** `O(k)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int kthElement(vector<int>& a, vector<int>& b, int k) {
>         size_t i = 0, j = 0;
>         int last = 0;
>         while (k--) {                              // merge step by step
>             if (j == b.size() || (i < a.size() && a[i] <= b[j])) last = a[i++];
>             else last = b[j++];
>         }
>         return last;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> make a the smaller array (size n), b has size m
> lo = max(0, k - m), hi = min(k, n)
> while lo <= hi:
>     cut1 = (lo + hi) / 2, cut2 = k - cut1
>     l1 = a[cut1-1] or -inf,  r1 = a[cut1] or +inf
>     l2 = b[cut2-1] or -inf,  r2 = b[cut2] or +inf
>     if l1 <= r2 and l2 <= r1: return max(l1, l2)
>     if l1 > r2: hi = cut1 - 1
>     else: lo = cut1 + 1
> ```

> [!info] Complexity
> **Time:** `O(log(min(n, m)))` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int kthElement(vector<int>& a, vector<int>& b, int k) {
>         if (a.size() > b.size()) return kthElement(b, a, k);
>         int n = a.size(), m = b.size();
>         int lo = max(0, k - m), hi = min(k, n);
>         while (lo <= hi) {
>             int cut1 = (lo + hi) / 2, cut2 = k - cut1;    // how many come from each array
>             int l1 = cut1 ? a[cut1 - 1] : INT_MIN, r1 = cut1 < n ? a[cut1] : INT_MAX;
>             int l2 = cut2 ? b[cut2 - 1] : INT_MIN, r2 = cut2 < m ? b[cut2] : INT_MAX;
>             if (l1 <= r2 && l2 <= r1) return max(l1, l2);
>             if (l1 > r2) hi = cut1 - 1;
>             else lo = cut1 + 1;
>         }
>         return -1;  // unreachable for valid k
>     }
> };
> ```

---
[[240-rat-in-a-maze|← Prev]] · [[00-index|All Problems]] · [[242-design-in-memory-file-system|Next →]]

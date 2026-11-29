---
number: 146
title: "Merge Two Sorted Arrays Without Extra Space"
difficulty: Core
topics: [Arrays, Sorting]
tags: [dsa, arrays, sorting]
status: todo
---
# Merge Two Sorted Arrays Without Extra Space

<span class="badge core">Core</span> <span class="badge topic">Arrays</span> <span class="badge topic">Sorting</span>

> [!abstract] Problem
> Given two sorted arrays `a` (size `n`) and `b` (size `m`), rearrange them **in place** so that, read one after the other, `a` then `b` form a single sorted sequence.
> - `a` keeps the `n` smallest elements and `b` the remaining `m`, both sorted.
> - Use only O(1) extra space.

## Examples

> [!example] Example 1
> **Input:** `a = [1, 4, 8, 10]`, `b = [2, 3, 9]`
> **Output:** `a = [1, 2, 3, 4]`, `b = [8, 9, 10]`

> [!example] Example 2
> **Input:** `a = [1, 3, 5, 7]`, `b = [0, 2, 6, 8, 9]`
> **Output:** `a = [0, 1, 2, 3]`, `b = [5, 6, 7, 8, 9]`

> [!example] Example 3
> **Input:** `a = [5]`, `b = [1]`
> **Output:** `a = [1]`, `b = [5]`
> **Explanation:** Single elements swap.

## Constraints

- `1 <= n, m <= 10^5`
- `-10^9 <= a[i], b[i] <= 10^9`

## Hints

> [!tip]- Hint 1
> Copying both into a third array, sorting it and writing back is easy, but it uses O(n + m) extra space.

> [!tip]- Hint 2
> **Gap method (Shell sort idea):** treat `a` and `b` as one array of length n + m. Start with gap = ceil((n + m) / 2); compare elements `gap` apart and swap if out of order; halve the gap (rounding up) until a pass with gap 1 finishes.

## Brute Force

> [!note]- Pseudo Code
> ```
> all = a + b
> sort all
> a = all[0 .. n-1], b = all[n .. n+m-1]
> ```

> [!info] Complexity
> **Time:** `O((n + m) log(n + m))` · **Space:** `O(n + m)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     void merge(vector<int>& a, vector<int>& b) {
>         vector<int> all(a);
>         all.insert(all.end(), b.begin(), b.end());  // extra O(n + m) buffer
>         sort(all.begin(), all.end());
>         for (size_t i = 0; i < a.size(); i++) a[i] = all[i];
>         for (size_t i = 0; i < b.size(); i++) b[i] = all[a.size() + i];
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> len = n + m, gap = ceil(len / 2)
> loop:
>     for i from 0 while i + gap < len:
>         compare element i and element i + gap (index < n → a, else b[index - n])
>         swap them if the first is larger
>     if gap == 1: break
>     gap = ceil(gap / 2)
> ```

> [!info] Complexity
> **Time:** `O((n + m) log(n + m))` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     void merge(vector<int>& a, vector<int>& b) {
>         int n = a.size(), m = b.size(), len = n + m;
>         auto at = [&](int i) -> int& { return i < n ? a[i] : b[i - n]; };  // view both arrays as one
>         int gap = (len + 1) / 2;
>         while (true) {
>             for (int i = 0; i + gap < len; i++)
>                 if (at(i) > at(i + gap)) swap(at(i), at(i + gap));
>             if (gap == 1) break;
>             gap = (gap + 1) / 2;
>         }
>     }
> };
> ```

---
[[145-number-of-distinct-substrings-in-a-string|← Prev]] · [[00-index|All Problems]] · [[147-implement-queue-using-arrays|Next →]]

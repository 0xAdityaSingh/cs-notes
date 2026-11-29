---
number: 154
title: "Book Allocation Problem"
difficulty: Pro
topics: [Binary Search]
tags: [dsa, binary-search]
status: todo
---
# Book Allocation Problem

<span class="badge pro">Pro</span> <span class="badge topic">Binary Search</span>

> [!abstract] Problem
> `arr[i]` is the number of pages in book `i`. Allocate the books to `m` students so that:
> - every student gets at least one book,
> - each student gets a **contiguous** block of books,
> - every book goes to exactly one student.
>
> Return the **minimum possible value of the largest number of pages** any student gets. If it's impossible (`m > n`), return `-1`.

## Examples

> [!example] Example 1
> **Input:** `arr = [12, 34, 67, 90]`, `m = 2`
> **Output:** `113`
> **Explanation:** Split `[12, 34, 67] | [90]` gives 113 and 90; no split does better.

> [!example] Example 2
> **Input:** `arr = [25, 46, 28, 49, 24]`, `m = 4`
> **Output:** `71`
> **Explanation:** `[25, 46] | [28] | [49] | [24]`.

> [!example] Example 3
> **Input:** `arr = [10, 20]`, `m = 3`
> **Output:** `-1`
> **Explanation:** Three students can't each get a book.

## Constraints

- `1 <= n, m <= 10^5`
- `1 <= arr[i] <= 10^6`

## Hints

> [!tip]- Hint 1
> For a fixed limit `L`, you can greedily check whether `m` students suffice: give books to a student until the next one would exceed `L`. Trying every `L` from `max(arr)` to `sum(arr)` works but is slow.

> [!tip]- Hint 2
> Feasibility is **monotonic**: if limit `L` works, any bigger limit works too. **Binary search** on `L` between `max(arr)` and `sum(arr)`.

## Brute Force

> [!note]- Pseudo Code
> ```
> if m > n: return -1
> for L from max(arr) to sum(arr):
>     if studentsNeeded(L) <= m: return L
>
> studentsNeeded(L): greedy count of contiguous blocks with sum <= L
> ```

> [!info] Complexity
> **Time:** `O((sum - max) · n)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int studentsNeeded(const vector<int>& arr, long long limit) {
>         int students = 1;
>         long long pages = 0;
>         for (int x : arr) {
>             if (pages + x > limit) { students++; pages = x; }
>             else pages += x;
>         }
>         return students;
>     }
> public:
>     int findPages(vector<int>& arr, int m) {
>         if (m > (int)arr.size()) return -1;
>         long long lo = *max_element(arr.begin(), arr.end()), hi = accumulate(arr.begin(), arr.end(), 0LL);
>         for (long long L = lo; L <= hi; L++)  // try every limit in order
>             if (studentsNeeded(arr, L) <= m) return (int)L;
>         return -1;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> if m > n: return -1
> lo = max(arr), hi = sum(arr)
> while lo < hi:
>     mid = (lo + hi) / 2
>     if studentsNeeded(mid) <= m: hi = mid      // feasible: try smaller
>     else: lo = mid + 1
> return lo
> ```

> [!info] Complexity
> **Time:** `O(n · log(sum))` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     int studentsNeeded(const vector<int>& arr, long long limit) {
>         int students = 1;
>         long long pages = 0;
>         for (int x : arr) {
>             if (pages + x > limit) { students++; pages = x; }
>             else pages += x;
>         }
>         return students;
>     }
> public:
>     int findPages(vector<int>& arr, int m) {
>         if (m > (int)arr.size()) return -1;
>         long long lo = *max_element(arr.begin(), arr.end()), hi = accumulate(arr.begin(), arr.end(), 0LL);
>         while (lo < hi) {
>             long long mid = lo + (hi - lo) / 2;
>             if (studentsNeeded(arr, mid) <= m) hi = mid;  // feasible: look for a smaller limit
>             else lo = mid + 1;
>         }
>         return (int)lo;
>     }
> };
> ```

---
[[153-generate-parentheses|← Prev]] · [[00-index|All Problems]] · [[155-implement-stack-using-queue|Next →]]

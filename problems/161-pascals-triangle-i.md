---
number: 161
title: "Pascal's Triangle I"
difficulty: Core
topics: [Arrays, Mathematics]
tags: [dsa, arrays, mathematics]
status: todo
---
# Pascal's Triangle I

<span class="badge core">Core</span> <span class="badge topic">Arrays</span> <span class="badge topic">Mathematics</span>

> [!abstract] Problem
> Given a row number `r` and a column number `c` (both **1-indexed**), return the element at that position in **Pascal's triangle**.
> - Row 1 is `[1]`; every inner element is the sum of the two elements above it.

## Examples

> [!example] Example 1
> **Input:** `r = 4`, `c = 2`
> **Output:** `3`
> **Explanation:** Row 4 is `1 3 3 1`.

> [!example] Example 2
> **Input:** `r = 5`, `c = 3`
> **Output:** `6`
> **Explanation:** Row 5 is `1 4 6 4 1`.

> [!example] Example 3
> **Input:** `r = 1`, `c = 1`
> **Output:** `1`

## Constraints

- `1 <= c <= r <= 30`
- The answer fits in a 64-bit integer.

## Hints

> [!tip]- Hint 1
> You could build the triangle row by row up to row `r`, but that does O(r²) work for one number.

> [!tip]- Hint 2
> The element is the binomial coefficient `C(r-1, c-1)`. Compute it with the running product `res = res * (n - i) / (i + 1)`, which stays an integer at every step.

## Brute Force

> [!note]- Pseudo Code
> ```
> row = [1]
> repeat r - 1 times:
>     next = [1]
>     for j from 1 to len(row) - 1: next.append(row[j-1] + row[j])
>     next.append(1)
>     row = next
> return row[c - 1]
> ```

> [!info] Complexity
> **Time:** `O(r²)` · **Space:** `O(r)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     long long pascalTriangleI(int r, int c) {
>         vector<long long> row = {1};
>         for (int i = 1; i < r; i++) {  // build each row from the previous one
>             vector<long long> next = {1};
>             for (int j = 1; j < (int)row.size(); j++) next.push_back(row[j - 1] + row[j]);
>             next.push_back(1);
>             row = next;
>         }
>         return row[c - 1];
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> n = r - 1, k = c - 1
> res = 1
> for i from 0 to k-1:
>     res = res * (n - i) / (i + 1)
> return res
> ```

> [!info] Complexity
> **Time:** `O(c)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     long long pascalTriangleI(int r, int c) {
>         long long n = r - 1, k = c - 1, res = 1;
>         for (long long i = 0; i < k; i++)
>             res = res * (n - i) / (i + 1);  // C(n, i+1) from C(n, i): exact division
>         return res;
>     }
> };
> ```

---
[[160-job-sequencing-problem|← Prev]] · [[00-index|All Problems]] · [[162-best-time-to-buy-and-sell-stock-iv|Next →]]

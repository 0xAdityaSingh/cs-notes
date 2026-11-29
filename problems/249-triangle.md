---
number: 249
title: "Triangle"
difficulty: Core
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Triangle

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> Given a `triangle` (row `i` has `i + 1` numbers), return the **minimum path sum from top to bottom**. From index `j` in one row you may move to index `j` or `j + 1` in the next row.

## Examples

> [!example] Example 1
> **Input:** `triangle = [[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]`
> **Output:** `11`
> **Explanation:** Path `2 → 3 → 5 → 1`.

> [!example] Example 2
> **Input:** `triangle = [[-10]]`
> **Output:** `-10`
> **Explanation:** Single row.

> [!example] Example 3
> **Input:** `triangle = [[1], [2, 3]]`
> **Output:** `3`
> **Explanation:** `1 → 2`.

## Constraints

- `1 <= triangle.length <= 200`
- `triangle[i].length == i + 1`
- `-10^4 <= triangle[i][j] <= 10^4`

## Hints

> [!tip]- Hint 1
> From cell `(i, j)` the best path is `triangle[i][j] + min(best(i+1, j), best(i+1, j+1))`. Plain recursion repeats subproblems.

> [!tip]- Hint 2
> Go **bottom-up**: start with the last row as `dp`, and for each row above set `dp[j] = triangle[i][j] + min(dp[j], dp[j+1])`. One array of size n is enough.

## Brute Force

> [!note]- Pseudo Code
> ```
> best(i, j):
>     if i == last row: return triangle[i][j]
>     return triangle[i][j] + min(best(i+1, j), best(i+1, j+1))
> return best(0, 0)
> ```

> [!info] Complexity
> **Time:** `O(2^n)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int best(vector<vector<int>>& t, int i, int j) {
>         if (i == (int)t.size() - 1) return t[i][j];
>         return t[i][j] + min(best(t, i + 1, j), best(t, i + 1, j + 1));  // both choices, no memo
>     }
> public:
>     int minimumTotal(vector<vector<int>>& triangle) { return best(triangle, 0, 0); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dp = copy of the last row
> for i from n-2 down to 0:
>     for j from 0 to i:
>         dp[j] = triangle[i][j] + min(dp[j], dp[j + 1])
> return dp[0]
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int minimumTotal(vector<vector<int>>& triangle) {
>         vector<int> dp = triangle.back();
>         for (int i = (int)triangle.size() - 2; i >= 0; i--)
>             for (int j = 0; j <= i; j++)
>                 dp[j] = triangle[i][j] + min(dp[j], dp[j + 1]);  // best path starting at (i, j)
>         return dp[0];
>     }
> };
> ```

---
[[248-move-zeros-to-end|← Prev]] · [[00-index|All Problems]] · [[250-design-twitter|Next →]]

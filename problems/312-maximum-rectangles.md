---
number: 312
title: "Maximum Rectangles"
difficulty: Pro
topics: [Stack & Queues, Matrix, Dynamic Programming]
tags: [dsa, stack-queues, matrix, dynamic-programming]
status: todo
---
# Maximum Rectangles

<span class="badge pro">Pro</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Matrix</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> Given a binary `matrix` of `'0'` and `'1'` characters, find the **largest rectangle containing only `'1'`s** and return its area.

## Examples

> [!example] Example 1
> **Input:** `matrix = [["1","0","1","0","0"], ["1","0","1","1","1"], ["1","1","1","1","1"], ["1","0","0","1","0"]]`
> **Output:** `6`
> **Explanation:** Rows 1–2, columns 2–4.

> [!example] Example 2
> **Input:** `matrix = [["0"]]`
> **Output:** `0`

> [!example] Example 3
> **Input:** `matrix = [["1"]]`
> **Output:** `1`

## Constraints

- `1 <= rows, cols <= 200`
- `matrix[i][j]` is `'0'` or `'1'`

## Hints

> [!tip]- Hint 1
> Treat each row as the floor of a **histogram**: `height[j]` = number of consecutive `'1'`s ending at this row in column `j`.

> [!tip]- Hint 2
> Then each row is the **Largest Rectangle in a Histogram** problem, solved in O(cols) with a monotonic stack. Take the best over all rows.

## Brute Force

> [!note]- Pseudo Code
> ```
> build 2D prefix sums of ones
> best = 0
> for every top-left (r1, c1) and bottom-right (r2, c2):
>     area = (r2 - r1 + 1) * (c2 - c1 + 1)
>     if ones in the rectangle == area: best = max(best, area)
> return best
> ```

> [!info] Complexity
> **Time:** `O(m² · n²)` · **Space:** `O(m · n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maximalRectangle(vector<vector<char>>& matrix) {
>         int m = matrix.size(), n = matrix[0].size();
>         vector<vector<int>> pre(m + 1, vector<int>(n + 1, 0));  // pre[i][j] = ones in [0,i) x [0,j)
>         for (int i = 0; i < m; i++)
>             for (int j = 0; j < n; j++)
>                 pre[i + 1][j + 1] = pre[i][j + 1] + pre[i + 1][j] - pre[i][j] + (matrix[i][j] == '1');
>         int best = 0;
>         for (int r1 = 0; r1 < m; r1++)
>             for (int c1 = 0; c1 < n; c1++)
>                 for (int r2 = r1; r2 < m; r2++)
>                     for (int c2 = c1; c2 < n; c2++) {  // every rectangle
>                         int area = (r2 - r1 + 1) * (c2 - c1 + 1);
>                         int ones = pre[r2 + 1][c2 + 1] - pre[r1][c2 + 1] - pre[r2 + 1][c1] + pre[r1][c1];
>                         if (ones == area) best = max(best, area);
>                     }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> height = array of n zeros, best = 0
> for each row:
>     for j: height[j] = (cell == '1') ? height[j] + 1 : 0
>     best = max(best, largestRectangleInHistogram(height))   // monotonic stack
> return best
> ```

> [!info] Complexity
> **Time:** `O(m · n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     int histogram(const vector<int>& h) {
>         int n = h.size(), best = 0;
>         stack<int> st;  // indices with increasing heights
>         for (int i = 0; i <= n; i++) {
>             int cur = i == n ? 0 : h[i];  // sentinel flushes the stack
>             while (!st.empty() && h[st.top()] >= cur) {
>                 int height = h[st.top()]; st.pop();
>                 int left = st.empty() ? -1 : st.top();
>                 best = max(best, height * (i - left - 1));
>             }
>             st.push(i);
>         }
>         return best;
>     }
> public:
>     int maximalRectangle(vector<vector<char>>& matrix) {
>         int n = matrix[0].size(), best = 0;
>         vector<int> height(n, 0);
>         for (auto& row : matrix) {
>             for (int j = 0; j < n; j++) height[j] = row[j] == '1' ? height[j] + 1 : 0;
>             best = max(best, histogram(height));
>         }
>         return best;
>     }
> };
> ```

---
[[311-count-palindromic-subsequences|← Prev]] · [[00-index|All Problems]] · [[313-longest-substring-with-at-most-k-distinct-characters|Next →]]

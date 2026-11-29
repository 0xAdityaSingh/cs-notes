---
number: 334
title: "Paint House"
difficulty: Core
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Paint House

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> A row of `n` houses must each be painted **red**, **blue** or **green**, and no two adjacent houses may have the same colour. `costs[i][c]` is the cost of painting house `i` with colour `c`.
>
> Return the **minimum total cost**.

## Examples

> [!example] Example 1
> **Input:** `costs = [[17,2,17],[16,16,5],[14,3,19]]`
> **Output:** `10`
> **Explanation:** Blue, green, blue: `2 + 5 + 3 = 10`.

> [!example] Example 2
> **Input:** `costs = [[7,6,2]]`
> **Output:** `2`

> [!example] Example 3
> **Input:** `costs = [[1,5,3],[2,9,4]]`
> **Output:** `5`
> **Explanation:** `1 + 4` or `3 + 2`.

## Constraints

- `1 <= n <= 100`
- `costs[i].length == 3`
- `1 <= costs[i][c] <= 20`

## Hints

> [!tip]- Hint 1
> The best total ending with house `i` painted colour `c` only depends on the best totals for house `i - 1` in the **other two** colours.

> [!tip]- Hint 2
> `dp[c] = costs[i][c] + min(dp[other1], dp[other2])`. Keep just the three values for the previous house.

## Brute Force

> [!note]- Pseudo Code
> ```
> paint(i, last):                  // min cost for houses i.., given house i-1 used colour last
>     if i == n: return 0
>     return min over c != last of costs[i][c] + paint(i + 1, c)
> return paint(0, none)
> ```

> [!info] Complexity
> **Time:** `O(3 · 2^n)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int paint(const vector<vector<int>>& costs, int i, int last) {
>         if (i == (int)costs.size()) return 0;
>         int best = INT_MAX;
>         for (int c = 0; c < 3; c++)
>             if (c != last) best = min(best, costs[i][c] + paint(costs, i + 1, c));  // try every colour
>         return best;
>     }
> public:
>     int minCost(vector<vector<int>>& costs) { return paint(costs, 0, -1); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> r, b, g = costs[0]
> for i in 1..n-1:
>     r, b, g = costs[i][0] + min(b, g),
>               costs[i][1] + min(r, g),
>               costs[i][2] + min(r, b)
> return min(r, b, g)
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int minCost(vector<vector<int>>& costs) {
>         int r = costs[0][0], b = costs[0][1], g = costs[0][2];
>         for (size_t i = 1; i < costs.size(); i++) {
>             int nr = costs[i][0] + min(b, g);  // house i red: previous was blue or green
>             int nb = costs[i][1] + min(r, g);
>             int ng = costs[i][2] + min(r, b);
>             r = nr; b = nb; g = ng;
>         }
>         return min({r, b, g});
>     }
> };
> ```

---
[[333-check-if-the-array-is-sorted-ii|← Prev]] · [[00-index|All Problems]] · [[335-convert-a-number-to-hexadecimal|Next →]]

---
number: 258
title: "Candy"
difficulty: Pro
topics: [Greedy Algorithms, Arrays]
tags: [dsa, greedy-algorithms, arrays]
status: todo
---
# Candy

<span class="badge pro">Pro</span> <span class="badge topic">Greedy Algorithms</span> <span class="badge topic">Arrays</span>

> [!abstract] Problem
> Children stand in a line, each with a `rating`. Give out candies so that:
> - every child gets **at least one** candy, and
> - a child with a **higher rating than a neighbour** gets **more** candies than that neighbour.
>
> Return the **minimum** total number of candies.

## Examples

> [!example] Example 1
> **Input:** `ratings = [1, 0, 2]`
> **Output:** `5`
> **Explanation:** Candies `2, 1, 2`.

> [!example] Example 2
> **Input:** `ratings = [1, 2, 2]`
> **Output:** `4`
> **Explanation:** Candies `1, 2, 1`: equal neighbours have no constraint.

> [!example] Example 3
> **Input:** `ratings = [1, 3, 4, 5, 2]`
> **Output:** `11`
> **Explanation:** Candies `1, 2, 3, 4, 1`.

## Constraints

- `1 <= n <= 2 * 10^4`
- `0 <= ratings[i] <= 2 * 10^4`

## Hints

> [!tip]- Hint 1
> Start everyone at 1 and keep fixing violations (raise a child to `neighbour + 1`) until nothing changes. That's correct but slow.

> [!tip]- Hint 2
> Split the rule in two: a **left-to-right** pass satisfies "more than the left neighbour", a **right-to-left** pass satisfies "more than the right neighbour" while keeping the larger value.

## Brute Force

> [!note]- Pseudo Code
> ```
> candy = array of n ones
> repeat until no change:
>     for i from 0 to n-1:
>         if i > 0 and r[i] > r[i-1] and candy[i] <= candy[i-1]: candy[i] = candy[i-1] + 1
>         if i < n-1 and r[i] > r[i+1] and candy[i] <= candy[i+1]: candy[i] = candy[i+1] + 1
> return sum(candy)
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int candy(vector<int>& ratings) {
>         int n = ratings.size();
>         vector<int> c(n, 1);
>         bool changed = true;
>         while (changed) {                       // relax until every rule holds
>             changed = false;
>             for (int i = 0; i < n; i++) {
>                 if (i > 0 && ratings[i] > ratings[i - 1] && c[i] <= c[i - 1]) { c[i] = c[i - 1] + 1; changed = true; }
>                 if (i + 1 < n && ratings[i] > ratings[i + 1] && c[i] <= c[i + 1]) { c[i] = c[i + 1] + 1; changed = true; }
>             }
>         }
>         return accumulate(c.begin(), c.end(), 0);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> candy = array of n ones
> for i from 1 to n-1:          // left neighbour rule
>     if r[i] > r[i-1]: candy[i] = candy[i-1] + 1
> for i from n-2 down to 0:     // right neighbour rule
>     if r[i] > r[i+1]: candy[i] = max(candy[i], candy[i+1] + 1)
> return sum(candy)
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int candy(vector<int>& ratings) {
>         int n = ratings.size();
>         vector<int> c(n, 1);
>         for (int i = 1; i < n; i++)
>             if (ratings[i] > ratings[i - 1]) c[i] = c[i - 1] + 1;
>         for (int i = n - 2; i >= 0; i--)
>             if (ratings[i] > ratings[i + 1]) c[i] = max(c[i], c[i + 1] + 1);  // keep both rules
>         return accumulate(c.begin(), c.end(), 0);
>     }
> };
> ```

---
[[257-unique-paths-ii|← Prev]] · [[00-index|All Problems]] · [[259-design-hit-counter|Next →]]

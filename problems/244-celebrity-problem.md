---
number: 244
title: "Celebrity Problem"
difficulty: Core
topics: [Stack & Queues]
tags: [dsa, stack-queues]
status: todo
---
# Celebrity Problem

<span class="badge core">Core</span> <span class="badge topic">Stack & Queues</span>

> [!abstract] Problem
> At a party of `n` people (labelled `0` to `n − 1`), `M[i][j] = 1` means person `i` knows person `j`. A **celebrity** is someone who is known by **everyone else** but knows **nobody**.
>
> Return the celebrity's index, or `-1` if there isn't one. `M[i][i]` is always `0`.

## Examples

> [!example] Example 1
> **Input:** `M = [[0,1,0],[0,0,0],[0,1,0]]`
> **Output:** `1`
> **Explanation:** Persons 0 and 2 both know 1, and 1 knows nobody.

> [!example] Example 2
> **Input:** `M = [[0,1],[1,0]]`
> **Output:** `-1`
> **Explanation:** Both people know each other, so neither is a celebrity.

> [!example] Example 3
> **Input:** `M = [[0]]`
> **Output:** `0`
> **Explanation:** A single person trivially qualifies.

## Constraints

- `1 <= n <= 3000`
- `M[i][j]` is `0` or `1`
- `M[i][i] = 0`

## Hints

> [!tip]- Hint 1
> Counting, for each person, how many people they know and how many know them answers it directly, in O(n²).

> [!tip]- Hint 2
> One question eliminates someone: if `a` knows `b`, then `a` isn't the celebrity; otherwise `b` isn't. Keep two pointers (or a stack), eliminate until one candidate is left, then verify that candidate.

## Brute Force

> [!note]- Pseudo Code
> ```
> for each person c:
>     knowsNobody = every M[c][j] == 0
>     knownByAll  = every M[i][c] == 1 for i != c
>     if both: return c
> return -1
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int celebrity(vector<vector<int>>& M) {
>         int n = M.size();
>         for (int c = 0; c < n; c++) {
>             bool ok = true;
>             for (int j = 0; j < n && ok; j++)
>                 if (j != c && (M[c][j] == 1 || M[j][c] == 0)) ok = false;  // c knows j, or j doesn't know c
>             if (ok) return c;
>         }
>         return -1;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> a = 0, b = n - 1
> while a < b:
>     if M[a][b] == 1: a += 1     // a knows someone: not the celebrity
>     else: b -= 1                // a doesn't know b: b is not the celebrity
> candidate = a
> verify: candidate knows nobody and everyone else knows candidate
> return candidate if verified else -1
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int celebrity(vector<vector<int>>& M) {
>         int n = M.size(), a = 0, b = n - 1;
>         while (a < b) {
>             if (M[a][b]) a++;  // a knows b, so a is out
>             else b--;          // a doesn't know b, so b is out
>         }
>         for (int j = 0; j < n; j++)
>             if (j != a && (M[a][j] || !M[j][a])) return -1;
>         return a;
>     }
> };
> ```

---
[[243-valid-parenthesis-checker|← Prev]] · [[00-index|All Problems]] · [[245-lfu-cache|Next →]]

---
number: 104
title: "Assign Cookies"
difficulty: Core
topics: [Greedy Algorithms, Sorting]
tags: [dsa, greedy-algorithms, sorting]
status: todo
---
# Assign Cookies

<span class="badge core">Core</span> <span class="badge topic">Greedy Algorithms</span> <span class="badge topic">Sorting</span>

> [!abstract] Problem
> Child `i` is content with a cookie of size at least `g[i]` (their greed). Cookie `j` has size `s[j]`. Each child gets **at most one** cookie and each cookie goes to at most one child. Return the **maximum number of content children**.

## Examples

> [!example] Example 1
> **Input:** `g = [1, 2, 3]`, `s = [1, 1]`
> **Output:** `1`
> **Explanation:** Both cookies have size 1, so only the child with greed 1 is content.

> [!example] Example 2
> **Input:** `g = [1, 2]`, `s = [1, 2, 3]`
> **Output:** `2`
> **Explanation:** Every child can be satisfied.

> [!example] Example 3
> **Input:** `g = [10]`, `s = []`
> **Output:** `0`
> **Explanation:** No cookies at all.

## Constraints

- `1 <= g.length <= 3 · 10^4`
- `0 <= s.length <= 3 · 10^4`
- `1 <= g[i], s[j] <= 2^31 - 1`

## Hints

> [!tip]- Hint 1
> Satisfy the **least greedy** children first, and give each one the **smallest cookie that is big enough**: a bigger cookie is never more useful for an easier child.

> [!tip]- Hint 2
> Sort both arrays and walk them with two pointers. If the current cookie fits the current child, both move on; otherwise the cookie is too small for everyone left, so skip it.

## Brute Force

> [!note]- Pseudo Code
> ```
> sort g
> used = all false
> content = 0
> for each child greed in g (ascending):
>     pick the smallest unused cookie with size >= greed (scan all cookies)
>     if found: mark it used, content += 1
> return content
> ```

> [!info] Complexity
> **Time:** `O(n · m)` · **Space:** `O(m)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int findContentChildren(vector<int>& g, vector<int>& s) {
>         sort(g.begin(), g.end());
>         vector<bool> used(s.size(), false);
>         int content = 0;
>         for (int greed : g) {
>             int pick = -1;
>             for (int j = 0; j < (int)s.size(); j++)  // smallest unused cookie that fits
>                 if (!used[j] && s[j] >= greed && (pick < 0 || s[j] < s[pick])) pick = j;
>             if (pick >= 0) { used[pick] = true; content++; }
>         }
>         return content;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> sort g, sort s
> i = 0 (child), j = 0 (cookie)
> while i < len(g) and j < len(s):
>     if s[j] >= g[i]: i += 1        // child i is content
>     j += 1                         // cookie j is used or too small
> return i
> ```

> [!info] Complexity
> **Time:** `O(n log n + m log m)` · **Space:** `O(1) extra`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int findContentChildren(vector<int>& g, vector<int>& s) {
>         sort(g.begin(), g.end());
>         sort(s.begin(), s.end());
>         int i = 0, j = 0;
>         while (i < (int)g.size() && j < (int)s.size()) {
>             if (s[j] >= g[i]) i++;  // this cookie satisfies the least greedy child left
>             j++;
>         }
>         return i;
>     }
> };
> ```

---
[[103-delete-a-node-in-bst|← Prev]] · [[00-index|All Problems]] · [[105-check-for-symmetrical-bts|Next →]]

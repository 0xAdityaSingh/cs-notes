---
number: 324
title: "Rotate String"
difficulty: Core
topics: [Strings]
tags: [dsa, strings]
status: todo
---
# Rotate String

<span class="badge core">Core</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given two strings `s` and `goal`, return `true` if `s` can become `goal` after some number of **shifts**. A shift moves the leftmost character of `s` to the end (`"abcde"` → `"bcdea"`).

## Examples

> [!example] Example 1
> **Input:** `s = "abcde"`, `goal = "cdeab"`
> **Output:** `true`
> **Explanation:** Two shifts: `"abcde"` → `"bcdea"` → `"cdeab"`.

> [!example] Example 2
> **Input:** `s = "abcde"`, `goal = "abced"`
> **Output:** `false`

> [!example] Example 3
> **Input:** `s = "aa"`, `goal = "a"`
> **Output:** `false`
> **Explanation:** Shifts never change the length.

## Constraints

- `1 <= s.length, goal.length <= 100`
- Lowercase English letters only.

## Hints

> [!tip]- Hint 1
> Every rotation of `s` appears as a substring of `s + s`.

> [!tip]- Hint 2
> So the answer is: equal lengths **and** `goal` occurs in `s + s`. Use KMP to make that search linear.

## Brute Force

> [!note]- Pseudo Code
> ```
> if lengths differ: return false
> for shift in 0..n-1:
>     if s rotated by shift == goal: return true
> return false
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool rotateString(string s, string goal) {
>         if (s.size() != goal.size()) return false;
>         int n = s.size();
>         for (int k = 0; k < n; k++)  // try every rotation
>             if (s.substr(k) + s.substr(0, k) == goal) return true;
>         return false;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> if lengths differ: return false
> text = s + s
> build KMP failure table for goal
> run KMP over text; return true if goal is found
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool rotateString(string s, string goal) {
>         if (s.size() != goal.size()) return false;
>         string text = s + s;
>         int m = goal.size();
>         vector<int> fail(m, 0);  // KMP prefix function of goal
>         for (int i = 1, k = 0; i < m; i++) {
>             while (k && goal[i] != goal[k]) k = fail[k - 1];
>             if (goal[i] == goal[k]) k++;
>             fail[i] = k;
>         }
>         for (int i = 0, k = 0; i < (int)text.size(); i++) {
>             while (k && text[i] != goal[k]) k = fail[k - 1];
>             if (text[i] == goal[k]) k++;
>             if (k == m) return true;
>         }
>         return false;
>     }
> };
> ```

---
[[323-correct-bst-with-two-nodes-swapped|← Prev]] · [[00-index|All Problems]] · [[325-search-in-2d-matrix-ii|Next →]]

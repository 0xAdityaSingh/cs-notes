---
number: 243
title: "Valid Parenthesis Checker"
difficulty: Pro
topics: [Greedy Algorithms, Strings]
tags: [dsa, greedy-algorithms, strings]
status: todo
---
# Valid Parenthesis Checker

<span class="badge pro">Pro</span> <span class="badge topic">Greedy Algorithms</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given a string `s` of `'('`, `')'` and `'*'`, return `true` if it can be made **valid**. Each `'*'` can be treated as `'('`, `')'` or an empty string.
>
> A string is valid if every `'('` has a matching `')'` after it, every `')'` has a matching `'('` before it, and an empty string counts as valid.

## Examples

> [!example] Example 1
> **Input:** `s = "(*)"`
> **Output:** `true`
> **Explanation:** Treat `*` as empty.

> [!example] Example 2
> **Input:** `s = "(*))"`
> **Output:** `true`
> **Explanation:** Treat `*` as `(`.

> [!example] Example 3
> **Input:** `s = ")("`
> **Output:** `false`
> **Explanation:** The first `)` has nothing to match.

## Constraints

- `1 <= s.length <= 100`
- `s[i]` is `'('`, `')'` or `'*'`

## Hints

> [!tip]- Hint 1
> Try every choice for every `*` and track the number of open brackets. That's correct but explodes as 3^k.

> [!tip]- Hint 2
> Track the **range** of possible open counts `[lo, hi]`: `(` raises both, `)` lowers both, `*` lowers `lo` and raises `hi`. Fail if `hi < 0`; clamp `lo` at 0; the answer is whether `lo == 0` at the end.

## Brute Force

> [!note]- Pseudo Code
> ```
> ok(i, open):
>     if open < 0: return false
>     if i == len(s): return open == 0
>     if s[i] == '(': return ok(i + 1, open + 1)
>     if s[i] == ')': return ok(i + 1, open - 1)
>     return ok(i + 1, open + 1) or ok(i + 1, open - 1) or ok(i + 1, open)   // '*'
> return ok(0, 0)
> ```

> [!info] Complexity
> **Time:** `O(3^k), k = number of '*'` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     bool ok(const string& s, int i, int open) {
>         if (open < 0) return false;
>         if (i == (int)s.size()) return open == 0;
>         if (s[i] == '(') return ok(s, i + 1, open + 1);
>         if (s[i] == ')') return ok(s, i + 1, open - 1);
>         return ok(s, i + 1, open + 1) || ok(s, i + 1, open - 1) || ok(s, i + 1, open);  // try all three
>     }
> public:
>     bool checkValidString(string s) { return ok(s, 0, 0); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> lo = 0, hi = 0          // smallest and largest possible number of open '('
> for c in s:
>     if c == '(': lo += 1, hi += 1
>     if c == ')': lo -= 1, hi -= 1
>     if c == '*': lo -= 1, hi += 1
>     if hi < 0: return false
>     lo = max(lo, 0)
> return lo == 0
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool checkValidString(string s) {
>         int lo = 0, hi = 0;  // range of possible open-bracket counts
>         for (char c : s) {
>             if (c == '(') { lo++; hi++; }
>             else if (c == ')') { lo--; hi--; }
>             else { lo--; hi++; }
>             if (hi < 0) return false;      // too many ')' even if every '*' is '('
>             lo = max(lo, 0);
>         }
>         return lo == 0;
>     }
> };
> ```

---
[[242-design-in-memory-file-system|← Prev]] · [[00-index|All Problems]] · [[244-celebrity-problem|Next →]]

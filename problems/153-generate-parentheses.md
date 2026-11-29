---
number: 153
title: "Generate Parentheses"
difficulty: Core
topics: [Recursion & Backtracking]
tags: [dsa, recursion-backtracking]
status: todo
---
# Generate Parentheses

<span class="badge core">Core</span> <span class="badge topic">Recursion & Backtracking</span>

> [!abstract] Problem
> Given `n` pairs of parentheses, return **all well-formed combinations**, in any order.

## Examples

> [!example] Example 1
> **Input:** `n = 3`
> **Output:** `["((()))", "(()())", "(())()", "()(())", "()()()"]`
> **Explanation:** 5 combinations (the 3rd Catalan number).

> [!example] Example 2
> **Input:** `n = 1`
> **Output:** `["()"]`

> [!example] Example 3
> **Input:** `n = 2`
> **Output:** `["(())", "()()"]`

## Constraints

- `1 <= n <= 8`

## Hints

> [!tip]- Hint 1
> You could build all `2^(2n)` strings of `(` and `)` and keep the balanced ones, but most are invalid.

> [!tip]- Hint 2
> Build the string left to right: add `(` while `open < n`, and add `)` only while `close < open`. Every string completed this way is valid.

## Brute Force

> [!note]- Pseudo Code
> ```
> for mask from 0 to 2^(2n) - 1:
>     s = string where bit k chooses '(' or ')'
>     if s is balanced: result.append(s)
> ```

> [!info] Complexity
> **Time:** `O(2^(2n) · n)` · **Space:** `O(n) + output`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<string> generateParenthesis(int n) {
>         vector<string> result;
>         int len = 2 * n;
>         for (int mask = 0; mask < (1 << len); mask++) {  // every possible string
>             string s;
>             int bal = 0;
>             bool ok = true;
>             for (int k = 0; k < len && ok; k++) {
>                 bool open = mask & (1 << k);
>                 s += open ? '(' : ')';
>                 bal += open ? 1 : -1;
>                 if (bal < 0) ok = false;
>             }
>             if (ok && bal == 0) result.push_back(s);
>         }
>         return result;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> build(s, open, close):
>     if s.length == 2n: result.append(s); return
>     if open < n: build(s + '(', open + 1, close)
>     if close < open: build(s + ')', open, close + 1)
> build("", 0, 0)
> ```

> [!info] Complexity
> **Time:** `O(4^n / sqrt(n)) (Catalan number of results)` · **Space:** `O(n) recursion + output`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     void build(string& s, int open, int close, int n, vector<string>& result) {
>         if ((int)s.size() == 2 * n) { result.push_back(s); return; }
>         if (open < n) { s.push_back('('); build(s, open + 1, close, n, result); s.pop_back(); }
>         if (close < open) { s.push_back(')'); build(s, open, close + 1, n, result); s.pop_back(); }  // only if it stays valid
>     }
> public:
>     vector<string> generateParenthesis(int n) {
>         vector<string> result;
>         string s;
>         build(s, 0, 0, n, result);
>         return result;
>     }
> };
> ```

---
[[152-reverse-pairs|← Prev]] · [[00-index|All Problems]] · [[154-book-allocation-problem|Next →]]

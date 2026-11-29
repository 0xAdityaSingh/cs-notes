---
number: 117
title: "Minimum Bracket Reversals to Balance an Expression"
difficulty: Core
topics: [Strings, Stack]
tags: [dsa, strings, stack]
status: todo
---
# Minimum Bracket Reversals to Balance an Expression

<span class="badge core">Core</span> <span class="badge topic">Strings</span> <span class="badge topic">Stack</span>

> [!abstract] Problem
> Given a string `s` containing only `'{'` and `'}'`, return the **minimum number of reversals** (turning `{` into `}` or vice versa) needed to make it balanced. If it can't be balanced, return `-1`.

## Examples

> [!example] Example 1
> **Input:** `s = "}{{}}{{{"`
> **Output:** `3`
> **Explanation:** After matching pairs, `}` and `{{{` remain: one `}` and three `{`. That needs `ceil(1/2) + ceil(3/2) = 3` reversals.

> [!example] Example 2
> **Input:** `s = "{{}}"`
> **Output:** `0`
> **Explanation:** Already balanced.

> [!example] Example 3
> **Input:** `s = "{{{"`
> **Output:** `-1`
> **Explanation:** Odd length can never balance.

## Constraints

- `1 <= s.length <= 10^5`
- `s[i]` is `'{'` or `'}'`

## Hints

> [!tip]- Hint 1
> First cancel every matched pair. What's left always looks like `}}}...{{{`: some unmatched closers followed by unmatched openers.

> [!tip]- Hint 2
> With `close` unmatched `}` and `open` unmatched `{`, the answer is `ceil(close/2) + ceil(open/2)`. You don't need a stack: count `open` and, when a `}` has no open to match, count it as `close`.

## Brute Force

> [!note]- Pseudo Code
> ```
> if length is odd: return -1
> stack = []
> for c in s:
>     if c == '}' and stack not empty and stack.top == '{': stack.pop()
>     else: stack.push(c)
> count '{' (open) and '}' (close) left in stack
> return ceil(open / 2) + ceil(close / 2)
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n) stack`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int countRev(string s) {
>         if (s.size() % 2) return -1;
>         stack<char> st;
>         for (char c : s) {
>             if (c == '}' && !st.empty() && st.top() == '{') st.pop();  // matched pair
>             else st.push(c);
>         }
>         int open = 0, close = 0;
>         while (!st.empty()) { (st.top() == '{' ? open : close)++; st.pop(); }
>         return (open + 1) / 2 + (close + 1) / 2;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> if length is odd: return -1
> open = 0, close = 0
> for c in s:
>     if c == '{': open += 1
>     else if open > 0: open -= 1
>     else: close += 1
> return ceil(open / 2) + ceil(close / 2)
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int countRev(string s) {
>         if (s.size() % 2) return -1;
>         int open = 0, close = 0;  // unmatched '{' and '}'
>         for (char c : s) {
>             if (c == '{') open++;
>             else if (open > 0) open--;
>             else close++;
>         }
>         return (open + 1) / 2 + (close + 1) / 2;
>     }
> };
> ```

---
[[116-find-missing-number|← Prev]] · [[00-index|All Problems]] · [[118-bellman-ford-algorithm|Next →]]

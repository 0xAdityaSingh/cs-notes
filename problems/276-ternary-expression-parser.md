---
number: 276
title: "Ternary Expression Parser"
difficulty: Core
topics: [Stack & Queues, Strings]
tags: [dsa, stack-queues, strings]
status: todo
---
# Ternary Expression Parser

<span class="badge core">Core</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> You're given a valid **nested ternary expression** made of digits `0-9`, `T`, `F`, `?` and `:`. Evaluate it and return the result as a string.
> - `c ? x : y` means "if `c` is `T` then `x` else `y`".
> - Expressions group **right to left**: `T?1:F?2:3` means `T ? 1 : (F ? 2 : 3)`.
> - Every number is a single digit, and the result is always a digit, `T` or `F`.

## Examples

> [!example] Example 1
> **Input:** `expression = "T?2:3"`
> **Output:** `"2"`
> **Explanation:** The condition is `T`, so the result is the first branch.

> [!example] Example 2
> **Input:** `expression = "F?1:T?4:5"`
> **Output:** `"4"`
> **Explanation:** Grouped as `F ? 1 : (T ? 4 : 5)` → `T ? 4 : 5` → `4`.

> [!example] Example 3
> **Input:** `expression = "T?T?F:5:3"`
> **Output:** `"F"`
> **Explanation:** Grouped as `T ? (T ? F : 5) : 3` → `T ? F : 5` → `F`.

## Constraints

- `5 <= expression.length <= 10^4` (or a single character)
- `expression` is a valid ternary expression.

## Hints

> [!tip]- Hint 1
> The first character is the condition. If you can find the `:` that matches the first `?`, you can split into the true branch and the false branch and recurse on one of them.

> [!tip]- Hint 2
> Scan from the **right** with a stack. When the top of the stack is `?`, the current character is a condition: pop `?`, the true value, `:` and the false value, and push the chosen value.

## Brute Force

> [!note]- Pseudo Code
> ```
> eval(e):
>     if e has length 1: return e
>     depth = 0
>     for i from 2 to end:              // find the ':' matching the '?' at index 1
>         if e[i] == '?': depth += 1
>         else if e[i] == ':':
>             if depth == 0:
>                 return e[0] == 'T' ? eval(e[2 .. i-1]) : eval(e[i+1 ..])
>             depth -= 1
> ```

> [!info] Complexity
> **Time:** `O(n²) (rescans and substring copies)` · **Space:** `O(n) recursion + substrings`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     string parseTernary(string e) {
>         if (e.size() == 1) return e;
>         int depth = 0;
>         for (size_t i = 2; i < e.size(); i++) {
>             if (e[i] == '?') depth++;
>             else if (e[i] == ':') {
>                 if (depth == 0)  // matches the first '?'
>                     return e[0] == 'T' ? parseTernary(e.substr(2, i - 2)) : parseTernary(e.substr(i + 1));
>                 depth--;
>             }
>         }
>         return e;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> stack = empty
> for i from n-1 down to 0:
>     c = e[i]
>     if stack not empty and stack.top == '?':
>         pop '?'; t = pop; pop ':'; f = pop
>         push (c == 'T' ? t : f)
>     else:
>         push c
> return stack.top
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     string parseTernary(string e) {
>         stack<char> st;
>         for (int i = (int)e.size() - 1; i >= 0; i--) {
>             char c = e[i];
>             if (!st.empty() && st.top() == '?') {
>                 st.pop();                    // '?'
>                 char t = st.top(); st.pop(); // true branch
>                 st.pop();                    // ':'
>                 char f = st.top(); st.pop(); // false branch
>                 st.push(c == 'T' ? t : f);   // c is the condition
>             } else {
>                 st.push(c);
>             }
>         }
>         return string(1, st.top());
>     }
> };
> ```

---
[[275-number-of-beautiful-integers-in-the-range|← Prev]] · [[00-index|All Problems]] · [[277-subtree-removal-game-with-fibonacci-tree|Next →]]

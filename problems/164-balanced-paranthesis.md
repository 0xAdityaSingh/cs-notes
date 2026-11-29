---
number: 164
title: "Balanced Parentheses"
difficulty: Core
topics: [Stack & Queues, Strings]
tags: [dsa, stack-queues, strings]
status: todo
---
# Balanced Parentheses

<span class="badge core">Core</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given a string `s` containing only `(`, `)`, `{`, `}`, `[` and `]`, return `true` if it is **balanced**:
> - every opening bracket is closed by the same type of bracket, and
> - brackets close in the correct order.

## Examples

> [!example] Example 1
> **Input:** `s = "()[]{}"`
> **Output:** `true`

> [!example] Example 2
> **Input:** `s = "([{}])"`
> **Output:** `true`
> **Explanation:** Properly nested.

> [!example] Example 3
> **Input:** `s = "(]"`
> **Output:** `false`
> **Explanation:** `(` is closed by `]`.

## Constraints

- `1 <= s.length <= 10^4`
- `s` contains only bracket characters.

## Hints

> [!tip]- Hint 1
> A balanced string always contains an adjacent pair like `()`, `[]` or `{}`. Removing pairs until none are left works, but rescans the string many times.

> [!tip]- Hint 2
> Scan once with a **stack**: push opening brackets; on a closing bracket, the top must be its matching opener. The stack must be empty at the end.

## Brute Force

> [!note]- Pseudo Code
> ```
> loop:
>     remove every "()", "[]", "{}" occurrence from s
>     if nothing was removed: break
> return s is empty
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isValid(string s) {
>         bool changed = true;
>         while (changed) {
>             changed = false;
>             for (string pair : {"()", "[]", "{}"}) {
>                 size_t pos;
>                 while ((pos = s.find(pair)) != string::npos) {  // delete innermost pairs
>                     s.erase(pos, 2);
>                     changed = true;
>                 }
>             }
>         }
>         return s.empty();
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> stack = empty
> for ch in s:
>     if ch is an opener: push ch
>     else:
>         if stack empty or top doesn't match ch: return false
>         pop
> return stack is empty
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isValid(string s) {
>         stack<char> st;
>         for (char ch : s) {
>             if (ch == '(' || ch == '[' || ch == '{') { st.push(ch); continue; }
>             if (st.empty()) return false;
>             char open = st.top(); st.pop();
>             if ((ch == ')' && open != '(') || (ch == ']' && open != '[') || (ch == '}' && open != '{'))
>                 return false;  // closed by the wrong type
>         }
>         return st.empty();
>     }
> };
> ```

---
[[163-count-subarrays-with-given-xor-k|← Prev]] · [[00-index|All Problems]] · [[165-minimize-max-distance-to-gas-station|Next →]]
